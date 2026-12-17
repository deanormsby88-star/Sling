"""Structured report schema that Claude fills in each week (validated with Pydantic)."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class FactorScores(BaseModel):
    """Each factor 0-5."""

    velocity: int = Field(description="0 = flat; 5 = more than 3x in 4 weeks (TikTok views, Google Trends, Amazon/Temu rank)")
    cross_platform: int = Field(description="0 = 1 platform; 5 = 4+ independent platforms (TikTok, Amazon, Temu/Shein, AliExpress/Alibaba, dropshippers, Google)")
    bogo_fit: int = Field(description="0 = poor for buy-one-get-one; 5 = low unit cost, high perceived value, and a natural reason to want two (gift one, one per room or car, pairs, consumable)")
    margin: int = Field(description="0 = landed cost over 40% of a realistic SA selling price; 5 = landed cost under 15%, so giving the second unit free still leaves a healthy margin")
    sa_gap: int = Field(description="0 = everywhere in SA already (Takealot, Temu SA and Shein SA at rock-bottom prices); 5 = strong abroad but barely sold in SA yet")
    shippability: int = Field(description="0 = bulky, heavy, fragile, liquid or lithium battery, high return risk; 5 = small, light, robust, flat-packs into a courier bag")
    longevity: int = Field(description="0 = one-video fad already fading; 5 = evergreen need or a product that has kept selling for a year or more")


class Evidence(BaseModel):
    source: str = Field(description="e.g. 'TikTok #tiktokmademebuyit', 'Amazon US Movers & Shakers', 'Temu SA best sellers', 'r/dropship'")
    finding: str = Field(description="The signal with a number where possible, e.g. 'Rank 412 -> 18 in Home & Kitchen in 7 days'")
    url: str = Field(description="Source URL, or empty string if none")


class Trend(BaseModel):
    name: str = Field(description="Canonical trend name; reuse the watchlist name if it is already on the watchlist")
    aliases: list[str]
    category: str = Field(description="e.g. 'Home', 'Kitchen', 'Beauty', 'Tech accessories', 'Car', 'Pets', 'Fitness', 'Outdoor'")
    hero_products: list[str] = Field(description="The 1-3 specific products driving the trend right now, described generically (no brand names unless the brand is the trend)")
    ip_status: Literal["generic", "branded", "dupe"]
    scores: FactorScores
    evidence: list[Evidence] = Field(description="Strongest signals this week, up to 5")
    why_now: str = Field(description="One sentence")
    bogo_angle: str = Field(description="Why a shopper would want two, and how to pitch the deal, in one sentence")
    price_note: str = Field(description="Factory price (Alibaba/1688/AliExpress), what Temu/Shein/Takealot charge in SA, and a suggested BOGO price, in rand where possible")
    sourcing_route: str = Field(description="e.g. 'generic: many 1688/Alibaba factories, MOQ 100; air freight' or 'NRCS LOA needed (mains powered)'")
    season_note: str = Field(description="When it sells best in SA, e.g. 'year-round', 'SA summer Oct-Feb', 'winter May-Aug', 'Black Friday gift'")
    weeks_to_season: int = Field(description="Whole weeks from today until its SA selling window opens; 0 if it is in season now or year-round; -1 if unknown")
    next_step: str = Field(description="Recommended next step: order samples, get quotes, test an ad, watch, or drop")
    tiktok_change: str = Field(description="Short change note or 'n/a'")
    amazon_change: str = Field(description="Amazon rank change note or 'n/a'")
    temu_shein_status: str = Field(description="e.g. 'Temu SA R89, top 10 in Home' or 'not found' or 'n/a'")
    sa_retail_status: str = Field(description="Takealot or other SA shops, e.g. 'not listed', 'Takealot R299, few reviews', or 'n/a'")
    safety_or_compliance_issue: bool = Field(description="True if there is an active recall, a safety warning, or it needs SA approval that cannot realistically be got (e.g. unapproved wireless, medical claims, banned import)")
    only_dupes_sourceable: bool = Field(description="True if the only cheap product copies a brand's design or name")
    seen_today: bool = Field(description="True if you found a fresh signal this week; False if carried over from the watchlist without new data")


class Alert(BaseModel):
    alert: str
    url: str


class Report(BaseModel):
    headline: str = Field(description="1-2 lines: the single most important change since last week's report")
    trends: list[Trend] = Field(description="Every watchlist item plus new candidates")
    dropshipper_picks: list[str] = Field(description="What popular dropshippers and product-research tools are calling winning products this week, with source")
    sa_market_pulse: list[str] = Field(description="Temu/Shein/Takealot moves in SA, SARS duty and VAT changes, courier news, ZAR exchange rate, freight")
    risk_alerts: list[Alert] = Field(description="Recalls, safety warnings, compliance problems, saturated or fading products")
    data_gaps: list[str] = Field(description="Sources you could not check this week and why")
