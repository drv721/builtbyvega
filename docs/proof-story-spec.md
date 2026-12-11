# Proof story spec: Southside Drops

> Draft 3, Dec 10, 2026. Daniel's answers to draft 1 and the handoff notes from the original Claude chat (`murakami_chat.md`, supplied by Daniel) are folded in. Built on the `rebuild` branch Dec 11 as a story player for preview; not live. Facts come only from the Southside Drops concept page (repo `drv721/murakami`, `index.html`, Aug 2026), that handoff, and Daniel. Anything marked **Daniel to confirm** stays out until he says yes.

## Why

The top of the site says what we believe ("You have the idea, we bring it to life") but not what that looks like. One true story, told fast, shows it: a half-joke turned into a full brand concept in one 12-hour session with AI tools. It is a proof of how we use AI, not a client result, and the section says so plainly.

It is not a V story. V is not named here; V stays in What We Do.

## Where it goes

New section 2.5, directly under the hero and above Our Approach.

- The hero's round down-arrow button points to this section instead of Our Approach.
- No new menu item. The menu stays Our Approach, What We Do, How We Work, About.

## Look

Inspired by Daniel's hand-drawn explainer video (9 slides), not a copy of it.

- **Drawings:** simple line drawings as inline SVG in the site's own colors. Lines in `--text`, one highlight per beat in `--accent`, thin strokes. No cream background, no navy and orange, no handwriting font.
- **Type:** headings in Instrument Serif, body in Instrument Sans, small labels and numbers in JetBrains Mono. All colors come from `tokens.css`.
- **Format:** real text on the page, so Google, AI tools and screen readers can read every word. No video and no images of text.
- **Layout:** a story player, one frame about one phone screen tall (decided Dec 11, replacing the stacked beats after Daniel found them far too long on mobile). Seven slides stack in the same frame, so the frame keeps the height of the tallest. On phones each slide is drawing, then text; from 900 px up they sit side by side. Under the frame: the tools line and the "not final art" caption.
- **Motion:** the player starts when it is mostly on screen and plays once, about 73 seconds, then stops on the last slide with a Replay button. On each slide a small pencil draws the line drawing in real time, the stamp, heading and line follow, and the renders arrive with the words they belong to (the Sakura Bomber wipes in over its own sketch). Controls: back, pause or play, next, and seven progress dots. A tap on the slide pauses it; a sideways swipe moves between slides. It pauses when scrolled away or when the tab is hidden. With reduced motion on, there is no autoplay and no pencil: each slide shows complete, and the buttons move between them.
- **Weight:** no new libraries. Plain CSS and a few lines of JS.

## Words

The section heading and label:

- Label: `Proof`
- Heading: **From a random text to a brand concept in 12 hours.**
- Line: "Ideas don't wait for a meeting. This one started in a hospital waiting room."

Then five beats. Each one has a time stamp label, a short heading, a line or two of text, and a drawing.

**1. 11:31 AM · The Bronx**
- Heading: *A ballgame on mute.*
- Text: "A broadcaster gave a new player a nickname, and a friend in another state texted: "We should trademark Southside Shogun." He was kidding. Probably."
- Drawing: a wall clock at 11:31 and a phone with a text bubble.

**2. 15 minutes**
- Heading: *One prompt. Four pieces of concept art.*
- Text: "Dan asked ChatGPT for a few designs. Fifteen minutes later, the friend wrote back: "BRO. This is actually REAL." That text is when a joke became a thought experiment."
- Drawing: four sketched tiles, then a reply bubble.

**3. The handoff**
- Heading: *Where one tool ran out, another took over.*
- Text: "More products, both colorways, hats, hoodies, jerseys. ChatGPT kept up until it didn't. Claude came in, not for the images but for the thinking."
- Drawing: a stack of blank slides with an arrow to a conversation.

**4. Not in the brief**
- Heading: *The best idea came out of the conversation.*
- Text: "A silk bomber jacket: 80s ballpark satin meets the Japanese sukajan. Nobody asked for it. It came out of talking the idea through."
- Drawing: a bomber jacket outline, with the embroidery drawn in the accent color.

**5. What AI got wrong**
- Heading: *Fast isn't the same as finished.*
- Text: "The tools invented lettering, put sleeves on a sleeveless jersey and added models when told not to. Free credits ran out mid-project. The sling bag took several rounds of Dan's own direction before it looked right. AI made it fast. Judgment made it good."
- Drawing: a render frame with the lettering scribbled out in the accent color.

**6. The tally**
- Heading: *What one session made.*
- Numbers, set large in JetBrains Mono with drawn tally marks: **12** hours · **5** concept lines · **11** AI renders · **$0** in new spend, with a small note: "using the ChatGPT and Claude plans we already had."
- Tools line: "ChatGPT for the spark. Claude for strategy, the deck and the code. Adobe Firefly and Leonardo for most of the renders. Gemini for the transit tee. ChatGPT again for the sling bag, built over several rounds of Dan's direction. Dan hadn't heard of Firefly or Leonardo before that night. Claude suggested them."
- Below the numbers, one plain line on scope: "Five concept lines, each with its own colors, products and drop date."

Close:

- "It never launched. It didn't have to. It showed how fast an idea becomes something real, with the right partner asking the right questions. That's the work we do for you."
- Button: "What's Your Idea?" linking to the form.

## Honesty rules for this section

- Labeled as a concept: "It never launched" stays in the close.
- No player name, no team name, no league or team logos, and no renders that show any of them. The story says "a broadcaster gave a new player a nickname" instead.
- No link to the old Southside Drops page. It names the player and is styled for another brand.
- "Southside Shogun" appears only as the friend's quoted joke, not as a product name.

## Also changes

- `public/index.md`: the same section as plain text, in the same place.
- `public/llms.txt`: no change unless the summary line changes.
- `docs/rebuild-spec.md` and `REBUILD.md`: section added to the page structure and the decision log.
- Accessibility: each drawing is `aria-hidden` and the text carries the story. Contrast stays within the measured token pairs.
- Checks before preview: axe, phone and desktop screenshots, 320 px and 200% zoom, reduced motion, no sideways scroll.

## The renders

Daniel wants as many renders shown as possible, in an interactive element.

The repo has 13 images (the 14 SVG files are one bat drawing repeated, not renders).

The handoff confirms 11 AI product renders (renders 03 to 24 in the repo) plus the 2 ChatGPT concept sheets. Tool per render is from the handoff.

**Cleared to show (10):**
- 04, Shogun graphic tee (Firefly)
- 05, Shogun hoodie (Firefly)
- 08, Shinobi mask-eye snapback (Leonardo)
- 13, Merciless kanji-stack tee (Leonardo)
- 18, Sakura Bomber, black satin (Leonardo; the star of beat 4)
- 19, Cherry Blossom women's kimono jacket (Leonardo)
- 20, Cherry Blossom men's kimono jersey (Firefly)
- 23, Nippon sling bag (ChatGPT, Dan's direction)
- 24, Nippon transit tee (Gemini)

**Shown for now (Daniel, Dec 10):**
- 06, Shogun sleeveless jersey (Firefly): designed around the player's name and number 55. The back lettering came out garbled, but the number still points to him. Recommendation was to leave it out; Daniel chose to keep it for now. Revisit before launch of the section.

**Left out (3):**
- 01 and 02, the first concept sheets: the team's logo appears in several places.
- 03, Shogun snapback: the handoff confirms the "SX" is the team's mark with a slash through it.

**Caption under the renders (required):** "AI concept renders. Lettering and kanji are AI-generated, unverified and not final art." The handoff notes that the tools invented characters (the Merciless tee does not show the intended word), so nothing may suggest the text is correct.

Each shown render is resized to about 800 px wide and saved as WebP (roughly 60 to 120 KB each), lazy loaded, with alt text naming the product. The files go in `public/images/southside/`.

## Story player (decided Dec 11, replaces the flip cards and slider)

Daniel asked for it to play like a video or slideshow when people scroll to it, with the renders moving along with the narration and a pencil drawing in real time, and with no cuts to the story (45 to 60 seconds is fine).

1. **11:31 AM · The Bronx.** Clock and phone drawn.
2. **15 minutes.** Four concept tiles drawn.
3. **The handoff.** A sketch, then the Shogun tee, hoodie, jersey (Firefly) and Shinobi snapback (Leonardo) arrive with tool tags.
4. **Not in the brief.** The pencil draws the bomber, the Sakura Bomber render wipes in over it, holds about 3 seconds, then the women's kimono jacket (Leonardo) and men's kimono jersey (Firefly).
5. **What AI got wrong.** The pencil sketches the sling bag, the final sling bag render (ChatGPT, Dan's direction) wipes in over it and holds, then the Merciless tee (Leonardo). The sketch shows the bag's shape only; it is not presented as an early AI version.
6. **The tally.** Tally marks drawn, numbers count up (12, 5, 11, $0), the $0 note, then the transit tee (Gemini).
7. **The point.** A lightbulb drawn, the close and the "What's Your Idea?" button.

Every word of the beats is real HTML text. Inactive slides are hidden from screen readers and the keyboard. Each render card names the product and the tool.

## Decided (Daniel, Dec 10)

0. Southside Drops is presented as a concept that never launched, here and anywhere else (including V demos). The Built by Vega project note that called it a sandbox "to be treated as real" is retired.

1. Say "in a hospital waiting room", with no hospital name and no mention of surgery. The point: an idea can spark anywhere.
2. $0 is fair. The only costs were existing $20 a month plans, a couple of dollars of use in total. The page says "$0 in new spend" with the note above.
3. Gemini did the final pass on one design.
4. The friend is quoted without a name.
5. Show as many renders as possible, in an interactive element.
6. Heading: "From a random text to a brand concept in 12 hours."
