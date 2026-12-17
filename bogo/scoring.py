"""Turn factor scores into a 0-100 score and a decision band.

Done in code, not by the model, so the maths is consistent from week to week.
"""

from __future__ import annotations

import config
from models import Trend


def total_score(trend: Trend) -> int:
    s = trend.scores.model_dump()
    return round(sum(max(0, min(5, s[f])) / 5 * w for f, w in config.WEIGHTS.items()))


def red_flags(trend: Trend) -> list[str]:
    flags = []
    if trend.safety_or_compliance_issue:
        flags.append("safety, recall or SA compliance problem")
    if trend.only_dupes_sourceable or trend.ip_status == "dupe":
        flags.append("only cheap version copies a brand")
    return flags


def band(trend: Trend, score: int) -> tuple[str, str]:
    """Return (band, reason). Red flags override the score."""
    flags = red_flags(trend)
    if flags:
        return "RED FLAG", "; ".join(flags)
    label = next(name for floor, name in config.BANDS if score >= floor)
    w = trend.weeks_to_season
    if label == "ACT" and 0 < w < config.MIN_WEEKS_TO_SEASON_FOR_ACT:
        return "PREPARE", f"scores {score} but its SA season opens in under {config.MIN_WEEKS_TO_SEASON_FOR_ACT} weeks; only worth it with stock ready to air-freight"
    return label, ""
