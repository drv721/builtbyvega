# DESIGN.md: builtbyvega.com
> Updated 2026-12-09 for the rebuild. Brand: Ledger in brick with periwinkle (chosen Dec 8, 2026; logo version 2 chosen Dec 9, 2026).
> Read with `brand/README.md`, `brand/tokens.css`, `brand/bbv-brand-one-pager.png` and `docs/rebuild-spec.md`. If this file and those disagree, those win.

## Principles
- Proof first, sales second. The page exists to verify a reputation, then to collect leads.
- Modern with a heritage look: generous space, thin rules, cream cards on oat paper.
- No gradients, no glows. Motion is limited to the few moves listed under "Signature details", each tied to the brand.
- Brand, copy and voice are locked by the spec. Audits and skills may suggest changes to colors, fonts, logo or copy; those go into REBUILD.md as notes and are not applied.

## Color
Use only the CSS variables from `brand/tokens.css`. Never hard-code a hex value in the page.

| Variable | Light | Dark | Use |
|---|---|---|---|
| `--bg` | #F1EADF oat | #111A2B lake night | page |
| `--surface` | #FAF6EF cream | #34476A lake card | cards |
| `--text` | #2B211C espresso | #F1EADF | body and headings |
| `--muted` | #66594F | #AEB4C2 | secondary text on the page |
| `--surface-muted` | = muted | #C3C8D4 | secondary text inside cards |
| `--line` | #DDD2C2 | #2A3650 | rules and borders on the page |
| `--surface-line` | = line | #566B93 | borders inside cards |
| `--accent` | #973421 brick | #E48A6E | buttons, links, seal |
| `--on-accent` | #FAF6EF | #111A2B | text on buttons |
| `--pop` | #4F58B0 periwinkle | #A9B0F2 | labels, dots, link underline |
| `--surface-pop` | = pop | #C4C9F7 | periwinkle inside cards |

Rule of thumb: inside a card use the `--surface-*` variables, on the page use the plain ones. Every pair in tokens.css passes 4.5:1, so stick to these pairs.

## Modes
- Default follows the device (`prefers-color-scheme`), which is the only rule tokens.css has.
- A toggle in the header overrides it and is saved in `localStorage` under `bbv_mode` (`light` or `dark`; no key means follow the device).
- `public/brand/tokens.css` is an unchanged copy of `brand/tokens.css`, linked from the page. Color values live only there; the page never repeats them.
- To force a mode, a small inline script in `<head>` (right after the tokens link, so it runs before first paint) switches the media condition of the tokens' dark rule: `all` forces dark, `not all` forces light, the original `(prefers-color-scheme: dark)` follows the device. It also sets `html[data-mode]` to the mode in effect, which the page CSS uses for logo swaps and the toggle icon.
- If brand/tokens.css changes, re-copy it to public/brand/. Never edit the copy.
- Logo files swap with the mode: "light" files on light backgrounds, "dark" files on dark.

## Type
Google Fonts, SIL OFL 1.1.

| Role | Font | Notes |
|---|---|---|
| Headings, logo | Instrument Serif | regular and italic; there is no bold, never fake one |
| Body, buttons | Instrument Sans | |
| Small labels, data | JetBrains Mono | uppercase, letter-spaced |

Syne, EB Garamond and Inter are out everywhere. Exactly one h1 (the hero).

## Logo
Master files in `brand/logo/`. The page uses copies in `public/brand/` (only files actually used).

| Place | File |
|---|---|
| Header | `bbv-lockup-light.svg` / `bbv-lockup-dark.svg` (seal plus wordmark) |
| Below about 64 px | `bbv-mark-*.svg` (small seal, no ring text) |
| Alternate | `bbv-seal-solid-*.svg` (solid stamp) |
| Footer | seal mark |
| Favicon | `favicon.svg` plus `png/favicon-32.png`, `-180.png`, `-512.png` |
| Open Graph image | made from the lockup PNG |

Never redraw, recolor or rebuild the logo in CSS or text. The old CSS split V is retired.

## Components (from the brand one-pager)
- Cards: `--surface` background, thin `--surface-line` border, rounded corners, generous padding.
- Primary button: pill shape, `--accent` fill, `--on-accent` text, Instrument Sans. Example label: "Start a project".
- Links: `--pop` or `--accent`, underline offset, never color alone to signal a link.
- Labels: JetBrains Mono, small, uppercase, letter-spaced.
- Rules: 1 px `--line`. Section dividers are drafting dimension lines (a hairline with end ticks).

## Signature details (approved by Daniel Dec 9, 2026)
- Time bar: a thin JetBrains Mono strip above the header with live local time, "NEW YORK CITY 2:14 PM · CHICAGO 1:14 PM" (NYC and CHI under 380 px). The footer keeps the locked "NEW YORK CITY · CHICAGO" unchanged.
- Idea box: the hero asks "What's your idea?" with a text field beside the "Start a project" button. Submitting carries the text into the form's message, jumps to the form and focuses the first empty field.
- Seal stamp: the solid seal (`bbv-seal-solid-*.svg`) presses onto the hero on load, rotated -8 degrees, set where it never covers type (above the headline on phones and tablets, beside the idea box from 960 px). The same press marks the thank-you card after a lead is sent.
- Drafting lines: on load, a vertical guide at the text edge and a horizontal guide under the headline draw in and cross like construction lines. Section dividers draw left to right as they come into view. Without JavaScript they are simply shown.
- "Start with this": a link on each service card that jumps to the form with the matching need already picked.
- Compact bar: once the header scrolls away, a slim bar with the small seal, the four section links and (on desktop) the mode toggle slides in. The section in view is underlined in `--pop` in both menus (`aria-current="location"`).
- With reduced motion on, every one of these appears in its final state with no movement.

## Page structure (locked by the spec)
1. Header: lockup, links About, Services, Work, Contact (order changed by Daniel Dec 9, 2026, to match the page), mode toggle.
2. Hero: "Ideas, activated." then, word for word, "We build and run your brand, marketing and customer experience." Button "Start a project" (to the form), second link "See the work".
3. Founder (About): Daniel's path, written about him by name. Daniel writes or approves every line.
4. Services: three blocks, no prices. V first (AI front desk plus marketing engine, one offer) with "Built by Vega. Run by V." beside it; then website and brand builds; then marketing and partnership strategy.
5. Work: three or four case studies (problem, what was built, result, tools, live link). Placeholder cards until Daniel supplies real results.
6. Contact: lead form plus a plain email link to the lead address.
7. Footer: seal mark, "NEW YORK CITY · CHICAGO", email, year.

## Voice
- "We", not "I". Daniel's bio is in third person by name.
- No em dashes.
- Never invent results, quotes, numbers or logos.
- V is named only in the services block.

## Motion and access
- Respect `prefers-reduced-motion`.
- Hover styles live inside `@media (hover: hover) and (pointer: fine)` so a tap never leaves a stuck hover. Press feedback comes from `:active`.
- While the brand fonts load, the page shows Georgia and Arial resized to the Instrument metrics (`@font-face` rules at the top of the page styles), so text does not jump. tokens.css stays unchanged.
- A skip link leads to the content for keyboard users.
- Touch first; tap targets at least 44 px.
- Alt text on every image. Visible focus states.
