# DESIGN.md: builtbyvega.com
> Updated 2026-12-09 for the Dec 9 design update: one blue theme, Chicago first, new sections.
> Read with `brand/README.md`, `brand/tokens.css`, `brand/bbv-brand-one-pager.png` and `docs/rebuild-spec.md` (section "Design rules"). If this file and those disagree, those win.

## Principles
- Proof first, sales second. The page exists to verify a reputation, then to collect leads.
- Modern with a heritage look: printed-program density (Dec 11), thin rules, numbered sections ("No. 1"), ledger rows on phones, outlined cards on lake blue. Sections are 48 to 76 px apart on desktop, 52 px on phones.
- No gradients, no glows. Motion is limited to the few moves listed under "Signature details".
- Brand, copy and voice are locked by the spec. Audits and skills may suggest changes to colors, fonts, logo or copy; those go into REBUILD.md as notes and are not applied.

## Color
One theme. There is no light mode, no dark mode and no toggle (Daniel: "blue will be the default"). Use only the CSS variables from `brand/tokens.css`; never hard-code a hex value in a page.

| Variable | Value | Use |
|---|---|---|
| `--bg` | #111A2B | page |
| `--text` | #F1EADF | body and headings |
| `--muted` | #A9B4C6 | secondary text |
| `--accent` | #E48A6E | labels, italic words, step numbers, links, place line, focus ring |
| `--beige` | #DAC9A6 | Our Approach pillar headings, tag outlines, arrow button ring, V card top rule |
| `--button` | #994639 | button fill |
| `--on-button` | #F1EADF | button text |
| `--email` | #8AB4F8 | email links |
| `--line` | #26344F | hairlines |
| `--card-line` | #3A4C6E | card borders, rules above pillars and steps |
| `--field-line` | #64789C | form field borders |

Cards have no fill. No periwinkle anywhere.

Contrast on #111A2B: text 14.6:1, muted 8.3:1, accent 6.8:1, beige 10.7:1, email 8.3:1, field borders 3.9:1, button text on rust 5.3:1. The rust fill against the page is 2.7:1. Decision from the Dec 9 audit: keep the fill, no ring. WCAG 1.4.11 asks 3:1 for what is needed to identify a control; a button that carries its own text label is identified by that text, so its edge does not need 3:1. The accent focus ring (6.8:1) covers keyboard users.

`public/brand/tokens.css` is an unchanged copy of `brand/tokens.css`. If one changes, copy it again; never edit the copy.

## Type
Google Fonts, SIL OFL 1.1.

| Role | Font | Notes |
|---|---|---|
| Headings, logo | Instrument Serif | regular and italic; there is no bold, never fake one |
| Body, buttons | Instrument Sans | |
| Small labels, data | JetBrains Mono | uppercase, letter-spaced, accent color |
| Place line | Instrument Sans 600 | uppercase, wide tracking, accent; matches the lockup's line |

Every "V" is upright Instrument Serif, even inside sans text (class `.v`). Syne, EB Garamond and Inter are out. Exactly one h1 (the hero).

While the brand fonts load, Georgia and Arial resized to the Instrument metrics stand in (`@font-face` rules at the top of the page styles), so text barely moves when the fonts arrive.

## Logo
Master files in `brand/logo/`, all Chicago first. The site uses copies in `public/brand/`, dark-background versions only.

| Place | File |
|---|---|
| Header | `bbv-lockup-dark.svg` (seal plus wordmark), inlined in the page as an unchanged copy; where the header coin shows, it covers the copy's seal exactly |
| Below about 64 px | `bbv-mark-dark.svg` (sample dashboard top bar) |
| Hero coin | front `bbv-seal-solid-dark.svg`, back `bbv-seal-dark.svg` |
| Thank-you stamp | `bbv-seal-solid-dark.svg` |
| Footer | `bbv-seal-dark.svg` |
| Favicon | `bbv-mark-solid-dark.svg` (copper circle, navy V) plus PNGs made from it: `-32.png`, `-180.png` (on the page blue, for iPhone home screens) and `-512.png` (also the Organization logo in structured data). Daniel chose it on Dec 10 over the brand's rust `favicon.svg`, which used a color the site does not. |
| Open Graph image | `public/og.png`, 1200 x 630, lockup and hero line on #111A2B |

Never redraw, recolor or rebuild the logo in CSS or text.

## Components
- Buttons: square corners (2 px), `--button` fill, `--on-button` text, Instrument Sans. Main label everywhere: "What's Your Idea?" (with the question mark, Daniel Dec 9).
- Arrow button: 52 px circle, `--beige` ring, down arrow, goes to Our Approach.
- Cards: outline only, `--card-line` border, square corners (Dec 11 heritage refinement; the story player, renders, photo and fields are square too); the V card adds a 3 px `--beige` top rule.
- Pillars and steps: a `--card-line` rule on top (was `--beige` until Daniel asked for quieter lines, Dec 10), mono accent number or label. The four Our Approach pillar headings are `--beige` to break up the white (Daniel, Dec 10).
- Tags ("Sample"): mono, `--beige` outline.
- Links: accent with underline; email links in `--email`. Never color alone.
- Rules: 1 px `--line`. Section dividers are off (Dec 11): the page background carries the structure instead.
- Background: drafting columns like the April 2026 coming-soon page, 12 hairlines across the page (6 below 700 px) in `--line` at 26% (halved Dec 11 after the first preview).
- Dateline: a small mono line above the header, "Taking new projects" with an accent dot, then "Chicago · New York City" (phones show the status only).
- Hero: fits the first screen on desktop (headline sized by screen width and height, up to 11rem) on two lines, smaller subhead, a filled "What's Your Idea?" plus a "See the proof" text link, and a big pale upright V behind it on the right (`--line` at 34%, decorative, hidden from screen readers).

## Page structure (locked by the spec)
1. Sticky header: lockup, Our Approach, What We Do, How We Work, About, "What's Your Idea?" button. Below 960 px the links fold into a Menu button. Where there is no hero coin, the lockup's seal turns as the coin.
2. Hero: "Ideas, *activated.*", the two lines of copy, "What's Your Idea?" and the "See the proof" link, the pale V, the coin.
3. Our Approach: four pillars.
4. What We Do: three cards (V card first), "Start with this" links, closing line.
5. How We Work: four steps, then the dashboard block linking to /sample-dashboard.
6. About: "Meet the founder", Daniel's three paragraphs about Dan Vega by name, with his headshot (on `--line` blue, 14 px radius, 1 px `--card-line` border like the cards; 220 px, beside the text from 800 px, above it on phones).
7. What's Your Idea?: lead form plus "Or write to" email link.
8. Footer: seal, "Chicago · New York City" place line, email, year.

`/sample-dashboard` (file `public/sample-dashboard.html`) is a separate read-only page for the made-up Harbor Street Bakery, marked "Sample" throughout and set to noindex.

## The coin
- Two sides: the solid stamp in front, the seal on the back. It turns once every 6 s at an even speed, without pauses. With reduced motion it stands still, front facing.
- A small script places it (Daniel, Dec 9 proofing): horizontally halfway between the right edge of the hero text (headline, paragraph and buttons) and the side of the page; vertically halfway between the top of the headline and the bottom of the buttons. Up to 264 px wide (300 until Dec 11) and shrunk until it is at least 28 px from every line of text. If it would be smaller than 132 px, there is no hero coin: the seal in the header becomes the same turning coin instead (Daniel, Dec 10): solid stamp in front, seal on the back, one even turn every 6 s, laid exactly over the lockup's seal. Always the case below 700 px. With reduced motion the header keeps the still seal.
- On screens 700 px and wider it stays hidden until placed, so nothing below jumps.
- The spec says copper foil. The brand bans gradients and glows, so the coin uses the seal files' flat colors with no foil sheen.

## Signature details (approved by Daniel Dec 9, 2026; restyled in blue)
- Drafting lines: on load a vertical guide at the text edge and a horizontal guide under the headline draw in; section dividers draw left to right as they come into view. Without JavaScript they are simply shown.
- "Start with this": a link on each service card that jumps to the form with the matching need already picked.
- Stamp: the solid seal presses onto the thank-you card after a lead is sent.
- Current section: the header link for the section in view is underlined in accent (`aria-current="location"`).
- With reduced motion, each appears in its final state with no movement.
- Dropped: the hero idea box and the slide-in compact bar (Dec 9 update), the clocks strip (Daniel's Dec 9 proofing).

## Voice
- "We", not "I". Daniel's bio is in third person by name.
- No em dashes.
- Never invent results, quotes, numbers or logos.
- V is named only in the What We Do block.

## Motion and access
- Respect `prefers-reduced-motion`.
- Hover styles live inside `@media (hover: hover) and (pointer: fine)` so a tap never leaves a stuck hover.
- Skip link, visible accent focus ring, sticky header accounted for with `scroll-padding-top`.
- Phones (below 600 px): 28 px side margins, type a step smaller (body 16 px, hero 48 px, section headings 32 px), 80 px between sections, smaller header lockup (56 px), tighter card padding, the contact form sits on the page without a card around it, and the dashboard preview drops its icon rail and stacks its project cards.
- Landmarks: header, main, footer. Every piece of content sits in one.
- Touch first; tap targets at least 44 px.
- Alt text on every image; decorative ones empty.
