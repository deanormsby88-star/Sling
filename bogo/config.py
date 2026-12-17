"""Settings for the BOGO Deals trendspotter.

BOGO Deals (Buy One Get One Deals) is a new South African e-commerce business from Just Imagine. It sells
general products to comfortable online shoppers, on a buy-one-get-one-free model. Edit this file to change
the watchlist, sources, weights or calendar. The weekly run reads it each time.
"""

REPORT_NAME = "BOGO Deals Trendspotter"
BUSINESS = "BOGO Deals"
MARKET = "South Africa"
RUN_DAY = "Thursday"
RUN_WEEKDAY = 3  # Monday = 0

# Every run covers the weekly sources; the first run of each month also covers the monthly ones.
MAX_NEW_CANDIDATES = 12

# ---------------------------------------------------------------------------
# Seed watchlist: broad, evergreen viral product categories. The weekly run re-scores these, names the
# specific products driving each one, and adds new candidates.
# ip: "generic" (unbranded, many factories), "branded" (only via the brand or its distributor),
# "dupe" (the only cheap version copies a brand's design or name: red flag)
# ---------------------------------------------------------------------------
SEED_WATCHLIST = [
    {"name": "Portable and neck fans", "aliases": ["neck fan", "handheld fan", "mini fan", "clip fan"], "ip": "generic"},
    {"name": "Ambient and LED lighting", "aliases": ["sunset lamp", "LED strip", "galaxy projector", "motion sensor light"], "ip": "generic"},
    {"name": "Cleaning gadgets", "aliases": ["spin scrubber", "electric scrubber", "cleaning gel", "lint remover"], "ip": "generic"},
    {"name": "Kitchen gadgets and organisers", "aliases": ["vegetable chopper", "oil sprayer", "fridge organiser", "silicone lids"], "ip": "generic"},
    {"name": "Phone accessories", "aliases": ["magnetic phone mount", "phone stand", "MagSafe-style wallet", "power bank"], "ip": "generic"},
    {"name": "Heatless hair tools", "aliases": ["heatless curlers", "satin curling rod", "hair claw clips"], "ip": "generic"},
    {"name": "Mini massagers and self-care tools", "aliases": ["mini massage gun", "ice roller", "gua sha", "scalp massager"], "ip": "generic"},
    {"name": "Car accessories", "aliases": ["car vacuum", "car organiser", "seat gap filler", "dash cam"], "ip": "generic"},
    {"name": "Pet gadgets", "aliases": ["pet hair remover", "slow feeder", "lick mat", "pet water fountain"], "ip": "generic"},
    {"name": "Insulated tumblers and bottles", "aliases": ["40oz tumbler", "insulated tumbler", "motivational water bottle"], "ip": "generic"},
    {"name": "Home storage and space savers", "aliases": ["vacuum storage bags", "under-bed storage", "over-door organiser"], "ip": "generic"},
    {"name": "Fitness accessories", "aliases": ["resistance bands", "ab roller", "grip strengthener", "pilates bar"], "ip": "generic"},
]

TIKTOK_HASHTAGS = ["#tiktokmademebuyit", "#amazonfinds", "#temufinds", "#founditonamazon", "#sheinhaul",
                   "#tiktokshopfinds", "#homegadgets", "#kitchengadgets", "#cleantok"]

# Phrases to search for in e-commerce news and seller communities.
KEYWORD_TRIGGERS = ["winning product", "best seller", "sold out", "viral product", "restock", "going viral",
                    "top dropshipping products", "trending products this week"]

# ---------------------------------------------------------------------------
# Sources to research each week, by cadence.
# ---------------------------------------------------------------------------
WEB_SOURCES = {
    "weekly": [
        "Amazon Best Sellers, Movers & Shakers, Hot New Releases and Most Wished For (US, UK and Amazon.co.za), across Home & Kitchen, Beauty, Electronics accessories, Sports, Pets, Automotive and Tools; new entrants and big rank jumps",
        "Temu South Africa best sellers, 'trending' and lightning-deal pages; what is being pushed and at what price",
        "Shein South Africa best sellers and trending lists, including Shein home, beauty and gadgets (not just clothing)",
        "Alibaba.com top-ranking and trending products, AliExpress best sellers and 'hot products', and 1688 hot lists: factory price floor, number of sellers, MOQ",
        "TikTok: Creative Center trending hashtags and top products (US, GB, ZA), TikTok Shop best sellers, and the hashtags " + ", ".join(TIKTOK_HASHTAGS) + ": top new videos and the products in them",
        "Dropshipping product research: what popular dropshippers and tools are calling winning products this week (public posts from Sell The Trend, Minea, Dropship.io, AutoDS, Ecomhunt, Kalodata, FastMoss, Shopify's trending-products articles, YouTube 'winning products' videos, and Reddit r/dropship, r/dropshipping, r/shopify, r/ecommerce)",
        "Google Trends rising shopping queries for ZA, US and GB, plus each watchlist item in ZA",
        "SA retail: Takealot best sellers and Daily Deals, OneDayOnly, Makro, Game and Mr Price Home new-in; whether watchlist products are already sold in SA and at what price",
        "Instagram and Facebook ads: which product ads are being run hardest (Meta Ad Library, search results about it); YouTube Shorts product reviews",
        "E-commerce news: search for " + ", ".join(KEYWORD_TRIGGERS),
        "Safety and import rules: NRCS (electrical products need a Letter of Authority), ICASA (wireless devices), SARS changes to duty and VAT on low-value imports, SA consumer complaints, and recalls (US CPSC, UK OPSS, EU Safety Gate) for watchlist product types",
        "SA trading conditions: ZAR exchange rate, China-SA air and sea freight rates, courier news (The Courier Guy, Pargo, PUDO), Temu and Shein's SA moves",
    ],
    "monthly": [
        "Monthly and quarterly e-commerce trend reports: Shopify, TikTok Shop, Meta, Google Shopping insights, Amazon seasonal stores",
        "SA online retail market data: World Wide Worx, Statista, BusinessTech and Daily Maverick e-commerce coverage, Takealot results",
        "Trade fairs and sourcing calendar news (Canton Fair, Yiwu, Global Sources, Hong Kong Electronics Fair)",
    ],
}

# ---------------------------------------------------------------------------
# Scoring framework (weights total 100). Each factor is scored 0-5.
# ---------------------------------------------------------------------------
WEIGHTS = {
    "velocity": 20,
    "cross_platform": 20,
    "bogo_fit": 15,
    "margin": 15,
    "sa_gap": 10,
    "shippability": 10,
    "longevity": 10,
}
FACTOR_LABELS = {
    "velocity": "Velocity",
    "cross_platform": "Cross-platform",
    "bogo_fit": "BOGO fit",
    "margin": "Margin",
    "sa_gap": "SA gap",
    "shippability": "Shippability",
    "longevity": "Longevity",
}
BANDS = [(75, "ACT"), (55, "PREPARE"), (35, "WATCH"), (0, "IGNORE")]
RISING_THRESHOLD = 10  # points up since last week's report
RETIRE_AFTER_DAYS = 30  # monthly clean-up of trends no longer seen
# Import runway: air freight 2-3 weeks, sea freight 8-12 weeks. A seasonal product needs at least this many
# weeks before its SA selling window opens to reach ACT.
MIN_WEEKS_TO_SEASON_FOR_ACT = 4

# ---------------------------------------------------------------------------
# Calendar: SA online retail moments. (month, day) is a fixed date; day=None means "during this month".
# ---------------------------------------------------------------------------
CALENDAR = [
    ((1, None), "SA back to school and January budget squeeze", "Value bundles, stationery, lunchboxes, organisers."),
    ((1, None), "SA summer (Dec-Feb)", "Fans, cooling, outdoor, travel and pool products."),
    ((2, 14), "Valentine's Day", "Gifting: lighting, self-care, jewellery boxes. A natural 'one for you, one for me' BOGO."),
    ((3, None), "Autumn change-over", "Start of heaters, blankets and storage interest."),
    ((4, None), "Canton Fair (April phases)", "Factory price discovery for winter and Black Friday."),
    ((5, None), "SA winter (May-Aug)", "Heated throws, hot-water bottles, draught stoppers, dehumidifiers, slippers."),
    ((5, None), "Mother's Day (second Sunday of May)", "Self-care tools, kitchen and home gifts."),
    ((6, None), "Father's Day (third Sunday of June)", "Car, tools, grilling and tech accessories."),
    ((7, None), "Amazon Prime Day (July)", "Shows which gadgets discount hardest; Amazon.co.za joins."),
    ((8, None), "Book Black Friday sea freight (Aug-Sep)", "Sea freight needs 8-12 weeks to land before November."),
    ((9, None), "Spring and summer prep", "Fans, outdoor and travel lines for Oct-Feb."),
    ((10, None), "Canton Fair (October phases)", ""),
    ((10, 31), "Black Friday stock must be in SA", ""),
    ((11, 11), "Singles' Day (11.11)", "Temu, Shein and AliExpress push their biggest sales in SA too."),
    ((11, None), "Black Friday and Cyber Monday (late November)", "SA's biggest online trading week."),
    ((12, 12), "Double 12 sale (12.12)", "Second big Temu, Shein and AliExpress sale."),
    ((12, 25), "Christmas and SA summer holidays", "Gifting, stocking fillers, travel and outdoor."),
]
