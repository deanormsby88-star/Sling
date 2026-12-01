# Sling website: project rules

This repository is the marketing website for **Sling**, a South African company that builds dedicated, managed teams of skilled professionals (finance and accounting first) for UK, US and Israeli firms. The old brand line "Small stone. Giant impact." must not appear anywhere on the site (Dean, Dec 2026).

## Read first, in this order

1. `docs/BRIEF.md`: audiences, sitemap, page content, functional and technical requirements, build plan.
2. `design-system/README.md`: brand book covering voice, logo, colour, type, layout and components.
3. `design-system/tokens.css` and `design-system/tokens.json`: every colour, font, spacing and radius value.
4. `design-system/components/`: component guidelines plus React reference versions.

`docs/reference/Sling_Teaser_Deck_v3.pdf` is the private investor deck the brand came from. Use it for context and tone only. Never copy its competitor names, pricing benchmarks or investor content onto the site.

## Working agreement

- **Keep it simple (Dean's decision, Nov 2026).** The site is a plain static marketing site in `site/`: HTML and CSS only, no framework, no build step, no web forms. Calls to action open an email (`mailto:`). The brief's Next.js stack, forms, CV upload and CRM routing are deferred.
- **Client-facing positioning (Dean, Nov 2026).** The site sells outsourced, managed teams that deliver excellent quality at a fraction of the cost, across finance, accounting and financial planning (including paraplanning), operations and admin, and customer experience. It is not finance-only. Do not name client countries or markets (no UK, US or Israel); the team's base in South Africa may be mentioned. Do not use the deck's pilot story ("one client, three to five roles, ninety days", Design/Build/Prove, "proof before promise") or the supporter, donation and unemployment material: that is investor content. Exception (Dean, Dec 2026): one sourced line on the About page links South African unemployment to the availability of talent.
- **Warm and human (Dean, Nov 2026).** The light theme is now the site default, with dark used only for closing call-to-action bands and the footer. Use photos of people working at computers at office desks, never generic boardroom or meeting shots and never home-working scenes (the site promises a secure office) (free Unsplash stock until there is a Sling photo shoot; credits in `site/images/CREDITS.md`). Copy is professional and polished, written as "we" and "you": warm but never casual (no slang, contractions in headings or chatty asides; Dean, Nov 2026). These override the brand book's dark-default and no-stock-photo rules below.
- **Operating facts (Dean, Dec 2026).** Teams work from the Sling office, never remotely or from home. Enquiries are answered within one to three working days. Training and quality assurance are the client's responsibility; Sling supports them. The Google Doc copy deck is where Dean edits copy: keep it in step with the site.
- **Where documents go (Dean, Dec 2026).** Save every Sling document Claude produces (PDFs, docs, research) to the "Sling" folder in Dean's Google Drive, not the Drive root.
- Keep `docs/OPEN-ITEMS.md` up to date with every placeholder you use and every decision Dean still needs to make.
- Ask before adding a paid service, a new dependency over ~50 kB, or any third-party script.

## Brand rules (non-negotiable)

- Use only values from `tokens.css`. Never hard-code a hex colour, font or pixel size in components.
- **Dark theme is the default** (`data-theme="dark"` on `<html>`). The light theme is for Careers detail and Legal pages.
- Cyan (`--accent`) is for fills, dots and rules. Cyan **text** uses `--accent-text`. Text on cyan uses `--on-accent`, never white.
- Logos come from `assets/logos/*.svg` only. Never retype the wordmark in a font, recolour the dot, or place the logo on cyan.
- Headings use Poppins (`--font-display`) and text uses Lato (`--font-body`), both from Google Fonts with `display=swap`.
- No drop shadows, gradients, emoji, stock photos or icon-on-every-card layouts.
- Every external statistic shows its source and date. Savings figures are "indicative" ranges; the approved range is 40–60% less than hiring locally.
- Copy is en-GB, plain and specific, with no exclamation marks or hype words.
- Do not name clients or competitors anywhere on the site.

## Engineering rules

- WCAG 2.2 AA: semantic HTML, a visible focus ring (`--focus-ring`, 2 px, 3 px offset), labelled form fields, and `prefers-reduced-motion` respected.
- Validate forms on the server, keep secrets in environment variables with an `.env.example`, and rate-limit form routes.
- Aim for Lighthouse 90+ on mobile. Images in AVIF or WebP with dimensions set.
- Keep the brand name and domain in one config constant, because the name may change after a trademark check.
