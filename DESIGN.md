# DESIGN.md: builtbyvega.com
> Updated 2026-12-11: Sumi & Shu (three colors, light only), one type scale, and the one-screen layout with panel cards, all live since Dec 11.
> Read with `brand/README.md`, `brand/tokens.css`, the brand book (`public/brand/index.html`, live at /brand/) and `docs/rebuild-spec.md` (section "Design rules"). If this file and those disagree, those win. The Dec 9 blue version of this file is in git history (commit 603cc26).

## Principles
- Proof first, sales second. The page exists to verify a reputation, then to collect leads.
- Modern with a heritage look: a printed program on warm paper. Thin rules, numbered sections, outlined cards with no fill, square corners, faint drafting columns behind everything.
- No gradients, no glows, no shadows. Motion is limited to the few moves listed under "Signature details".
- Brand, copy and voice are locked by the spec. Audits and skills may suggest changes to colors, fonts, logo or copy; those go into REBUILD.md as notes and are not applied.

## Color: Sumi & Shu
Three colors, light only (Daniel, Dec 11). There is no dark mode and no toggle. Both pages declare `color-scheme: only light` (meta tag and CSS), Chrome's documented opt-out from forced darkening; Samsung Internet may still darken pages on its own. Use only the CSS variables from `brand/tokens.css`; never hard-code a hex value in a page.

| Variable | Value | Use |
|---|---|---|
| `--bg` | #FEFCF8 | paper: the page (Silk #FCFAF2 lightened 50% with white) |
| `--text` | #1C1B1A | sumi: body, headings, outlines, tags, email links |
| `--accent` | #B03A1F | Shu: labels, italic words, numbers, links, place line, focus ring |
| `--button` | #B03A1F | button fill |
| `--on-button` | #FEFCF8 | button text |
| `--muted` | #545352 | secondary text (sumi 75% into paper) |
| `--field-line` | #82807E | form field borders (sumi 55%) |
| `--card-line` | #BFBDBA | card borders, rules (sumi 28%) |
| `--line` | #DEDCD9 | hairlines, drafting columns (sumi 14%) |
| `--beige`, `--email` | #1C1B1A | kept as names so older rules still work; both are sumi now |

Every value after the first three is sumi mixed into the paper at a set strength and saved as a fixed color. Cards have no fill. The one filled area allowed: a single solid Shu block with paper text per page, as at the top of the brand book (Daniel, Dec 14). Sumi and Shu still never touch.

Contrast on the paper: text 16.8:1, muted 7.5:1, Shu 5.9:1, field borders 3.8:1, button text on Shu 5.9:1. Accessibility scan (axe): 0 violations on both pages.

Measured share of color on screen: about 93% paper, 5% ink, 2% vermilion. A 60/30/10 split is for block layouts like social posts and print, not this page.

Why sumi: indigo ink buzzed beside vermilion where the two touch (the lockup, "Ideas, activated."); black has no hue, so it does not compete. Pure black was too harsh on near-white paper.

`public/brand/tokens.css` is an unchanged copy of `brand/tokens.css`. If one changes, copy it again; never edit the copy.

## Type
Google Fonts, SIL OFL 1.1.

| Role | Font | Notes |
|---|---|---|
| Headings, logo | Instrument Serif | regular and italic; there is no bold, never fake one |
| Body, buttons | Instrument Sans | |
| Small labels, data | JetBrains Mono | uppercase, letter-spaced, ink or vermilion only |
| Place line | Instrument Sans 600 | uppercase, wide tracking, accent; matches the lockup's line |

One size per kind of text (Daniel, Dec 11), set as variables at the end of the page's stylesheet:

| Variable | Size | Used for |
|---|---|---|
| (hero) | sized by the screen, 20% smaller since Dec 11 | "Ideas, activated." only |
| `--t-sub` | 22 to 28 px | serif subheads, landing rows, motto, sign-off, dashboard heading |
| `--t-body` | 17 px | body text everywhere |
| `--t-btn` | 16 px, 600 | buttons |
| `--t-small` | 14 px | footer and small print |
| `--t-label` | 12 px, .14em spacing | every mono label |

Every "V" is upright Instrument Serif, even inside sans text (class `.v`). Syne, EB Garamond and Inter are out. Exactly one h1 (the hero). While the brand fonts load, Georgia and Arial resized to the Instrument metrics stand in, so text barely moves when the fonts arrive.

## Logo
Master files in `brand/logo/` (the `*-light-aishu` files; "aishu" in the names is historical). The site uses copies in `public/brand/`. Sumi & Shu files go on the paper ground only.

| Place | File |
|---|---|
| Header | the lockup, inlined in the page and colored from tokens.css; the master is `bbv-lockup-light-aishu.svg`. Its seal turns as the coin (see below) |
| Coin | front `bbv-seal-solid-light-aishu.svg` (solid Shu stamp), back `bbv-seal-light-aishu.svg` |
| Thank-you stamp | `bbv-seal-solid-light-aishu.svg` |
| Footer | `bbv-seal-light-aishu.svg` |
| Below about 64 px | `bbv-mark-light-aishu.svg` (no ring text) |
| Browser tab | `bbv-favicon-aishu.svg` plus `-32.png`: the small mark with a paper fill inside the ring, so it reads on dark tab bars (Daniel, Dec 11) |
| iPhone home screen | `bbv-seal-light-aishu-180.png`: the full coin back on paper |
| Structured data logo | `bbv-seal-light-aishu-512.png` |
| Open Graph image | `public/og.png`, 1200 x 630, lockup and hero line on paper |

Smallest sizes: lockup 140 px wide, seal 64 px; below that, the mark. Never redraw, recolor or rebuild the logo in CSS or text.

## Layout: one screen and panel cards
- Landing (desktop): fits one screen with no page scroll. Header, the hero (headline on the left, intro and idea line on the right), then a ruled row of four section tiles: 01 Our Approach, 02 What We Do, 03 How We Work, 04 Proof of concept. Each tile has a number, title, one line and a small tag ("4 principles", "3 services", "4 steps · dashboard", "7 parts").
- Each tile opens its section as a card over the screen (a native `<dialog class="panel">`). Every card opens at the same size with its content centered, and fits one screen with no scroll (checked at 1280x720, 1440x800, 1920x1080). The section name shows once, in the card's bar. Cards have Back and Next links; About ends with "Close ×".
- Closing: Esc, the × button, a click outside, a swipe down on the bar, and the phone's Back button (each card adds a history entry). A shared link such as `/#process` opens that card.
- Phones: the top bar stays at the top; the hero, then the section rows and footer fill exactly one screen below it (a script measures the bar and footer). Cards are full-height sheets with the close button on top and Next pinned at the bottom.
- Header: lockup, the "Taking new projects" stamp (an outlined Shu tag that links to the form), "About", and a menu button listing every section. On phones About lives in the menu and the stamp in the footer.
- Hero: "Ideas, *activated.*" with "activated." in Shu and underlined, the two intro lines, and the idea line: the label "What's Your Idea?", a field ("A few words is plenty") and a "Start a project" button that carries the words into the form.
- Footer: seal (the stamp on phones), "Taking new projects", the place line, email, year.
- Background: drafting columns, 12 hairlines across the page (6 below 700 px) in `--line` at 26%.

## Components
- Buttons: Shu fill, paper text, Instrument Sans 600, square corners (2 px).
- Cards: outline only, `--card-line` border, square corners.
- Labels: mono, uppercase, 12 px, ink or Shu.
- Tags and the status stamp: mono, outlined.
- Links: Shu with underline; email links in ink with underline. Never color alone.
- Rules: 1 px `--line` or `--card-line`.

## Proof of concept (story player)
The Southside Drops story plays as a compact slideshow inside its card: line drawings drawn in with a moving pencil, then the text, then the AI renders, about 6 s per slide. It starts when the card first opens, plays once and stops with Replay. Pause and play, Back and Next, swipe, and progress dots. It pauses on touch, when hidden and when the tab is in the background. With reduced motion there is no autoplay and no pencil: finished drawings and plain crossfades. Facts and words are fixed by `docs/proof-story-spec.md`.

## The coin
Two sides: the solid Shu stamp in front, the outlined seal on the back. It is the lockup's seal in the header, turning once every 6 s at an even speed, without pauses. There is no hero coin. With reduced motion it stands still. Flat colors, no foil sheen.

## Signature details
- Drafting lines: on load, a vertical guide at the text edge draws in. Without JavaScript it simply shows.
- Stamp: the solid seal presses onto the thank-you card after a lead is sent.
- With reduced motion, each appears in its final state with no movement.

## Voice
- "We", not "I". Daniel's bio is in third person by name.
- No em dashes.
- Never invent results, quotes, numbers or logos.
- V is named only in the What We Do card.

## Motion and access
- Respect `prefers-reduced-motion`.
- Hover styles live inside `@media (hover: hover) and (pointer: fine)` so a tap never leaves a stuck hover.
- Skip link, visible Shu focus ring, focus moves into each card and back to its tile on close.
- Landmarks: header, main, footer. Every piece of content sits in one.
- Touch first; tap targets at least 44 px; form fields at least 16 px text so iPhone Safari does not zoom.
- Alt text on every image; decorative ones empty.

## Sample dashboard
`/sample-dashboard` (file `public/sample-dashboard.html`) is a separate read-only page for the made-up Harbor Street Bakery, marked "Sample" throughout and set to noindex. Same tokens, same light-only setting, same icons.

## Southside Drops pages
`/southside-drops/` is the full case study: the Built by Vega frame (header, footer, type, Sumi & Shu, light only) around the concept's slides, which keep their own palettes (Shogun, Merciless, Blossom, Shinobi, Nippon). `/southside-drops/shop/` is the store concept in the Southside Drops brand (black, silver, white, one red slash; Anton, Archivo, Noto Sans JP) with no Built by Vega colors and nothing for sale. The concept colors live only in `public/southside-drops/concept.css`, so neither page repeats a hex value in its own styles. Both pages are generated by `docs/southside/build.py`. The Southside Drops logo (red seal with 南側, SOUTHSIDE over DROPS) is `public/southside-drops/logo.svg`, drawn as outlines by `docs/southside/logo.py`; it sits on a black tile on the case study.
