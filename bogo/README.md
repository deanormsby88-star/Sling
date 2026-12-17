# BOGO Deals Trendspotter

A weekly product-trend report for BOGO Deals (Buy One Get One Deals), a South African online shop selling general
products to comfortable online shoppers. It is a second version of the Just Imagine toy trendspotter in
`../trendspotter/`, with its own sources, scoring and report page.

Every Thursday a scheduled Claude task follows `RUNBOOK.md`: it researches Amazon, Temu, Shein, Alibaba/AliExpress/1688,
TikTok (`#tiktokmademebuyit` and related hashtags), dropshipper "winning product" lists and SA shops, scores each
trend with `scoring.py`, and updates the report page on claude.ai.

Edit `config.py` to change the watchlist, sources, scoring weights or calendar.
