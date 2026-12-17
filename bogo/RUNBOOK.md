# Weekly BOGO Deals Trendspotter run

Instructions for the scheduled Claude session that runs every Thursday morning (SAST). Follow them in order,
without asking questions: nobody is watching the run. The Sling website rules in the repository's CLAUDE.md
apply to `site/`, not to this folder.

Report page: https://claude.ai/artifact/Sk5KGdH7XGoofcxrZDPusP

## 1. Get the code and last week's page

Work in a fresh copy of the branch inside your scratchpad directory, so the repository checkout you started in
stays untouched:

```bash
BG="<your scratchpad directory>/bogo"
git clone -q --depth 1 -b claude/daily-trendspotter-email-ckgq0l https://github.com/deanormsby88-star/Sling "$BG"
cd "$BG/bogo"
python -m pip install -q -r requirements.txt   # python -m pip, so packages go to the Python that runs build.py
mkdir -p out
```

Read the report page with the Artifact tool: `action: "read"`, the `url` above, `path: "index.html"` and
`out_dir` set to your scratchpad. That saves the full page to a local file and names it: copy that file to
`out/previous.html`. If it names no file, read again without `path` and write the
`<script type="application/json" id="trendspotter-state">...</script>` block to `out/previous.html`, character for
character. Check the history block arrived, because without it the history resets:

```bash
grep -c 'id="trendspotter-state"' out/previous.html   # must print 1
```

## 2. Print this week's brief

```bash
python build.py context --previous out/previous.html
```

## 3. Research

Use web search and web fetch to work through every source in the brief, in parallel batches. Many shops refuse
automated page reads (Amazon, Temu, Shein, TikTok, AliExpress, Takealot). If a site fails twice, rely on search
results for it and record the gap in `data_gaps`. Network access is unrestricted, so a failed read means the site
refused an automated reader; do not suggest changing settings. Aim for about 35 to 50 searches plus page reads.
Spend the effort where it changes a decision: confirm promising products on more platforms and pin down prices.
Minimum depth, every week:
- At least 6 new candidates beyond the watchlist, from TikTok, dropshipper lists and the best-seller pages.
- For every trend at ACT or PREPARE, a factory price (Alibaba, 1688 or AliExpress) and at least one SA price
  (Temu SA, Shein SA, Takealot or PriceCheck), so the margin score rests on numbers. Say "not found" only after trying.
- Where Amazon's own pages fail, search for third-party copies of its lists (e.g. "Amazon movers and shakers home
  kitchen this week") rather than leaving Amazon empty.

What Dean needs to know:

- BOGO Deals (Buy One Get One Deals) is a new South African online shop from Dean, who also runs Just Imagine, a
  toy importer. It sells general products to comfortable online shoppers, on a buy-one-get-one-free offer.
- So the best products are cheap to land, look worth much more than they cost, and give a shopper a reason to want
  two: one to gift, one per room or car, pairs, or a consumable. Products that are expensive per unit, or that nobody
  needs two of, are weak fits even when they are viral.
- The deal halves the effective price, so margin matters more than usual. Work out a rough landed cost (factory price
  plus about 30-50% for freight, duty and VAT on small air shipments) and compare it with what Temu, Shein and
  Takealot charge in SA.
- Temu and Shein already ship to SA directly at very low prices. A product sold there for R50 is hard to beat;
  favour products that are strong abroad but not yet everywhere in SA, or where a bundle beats Temu's single price.
- Imports come from China. Air freight takes about 2-3 weeks; sea freight 8-12 weeks.
- `#tiktokmademebuyit` and dropshipper "winning product" lists are early signals; Amazon and Temu best sellers
  confirm. Act on products confirmed on at least 3 platforms. A single-platform spike is "watch".
- Name the actual products driving each trend (`hero_products`), described generically.
- Never recommend dupes of branded products (Stanley-style tumblers with copied logos, fake Dyson, and so on).
  Flag compliance: mains-powered products need an NRCS Letter of Authority; Bluetooth and Wi-Fi devices need ICASA
  approval; lithium batteries complicate air freight; medical, cosmetic-ingredient or supplement claims are risky.
  Set `safety_or_compliance_issue` only where the problem cannot realistically be solved; otherwise note it in
  `sourcing_route`.

## 4. Write the report JSON

Write `out/report.json`, matching the `Report` model in `models.py`. Print the schema with:

```bash
python -c "import json, models; print(json.dumps(models.Report.model_json_schema(), indent=1))"
```

Rules:
- Include every watchlist item, plus up to 12 new candidates. Reuse the watchlist name for items already on it, and
  merge synonyms into one trend. A new candidate can be a category or one standout product.
- Score each factor 0-5 from the evidence only. Where a watchlist item has no fresh signal, keep its scores close to
  last week's and set `seen_today` to false.
- `weeks_to_season`: 0 if it sells year-round or is in season now; otherwise weeks until its SA season opens; -1 if unknown.
- Up to 5 evidence items per trend, each with a number, a source and a URL where you have one. Never invent URLs;
  use an empty string instead.
- Prices in rand where possible, with the exchange rate used. Every statistic names its source and date. Plain en-GB,
  specific, no hype words, no exclamation marks.

## 5. Build and publish

```bash
python build.py page --report out/report.json --previous out/previous.html --out out/bogo.html
```

If validation fails, fix `report.json` and run it again. Then publish `out/bogo.html` with the Artifact tool, passing
the report page `url` above so the same link updates. Do not pass `icon` or `capabilities`.

## 6. Finish

Do not commit or push anything. If a hook asks you to commit, reply that this run makes no repository changes.

End with a three-line summary: the headline, how many trends are at ACT and PREPARE, and any source that could not
be checked. If any step of this runbook did not work as written, add one line saying which and why.
