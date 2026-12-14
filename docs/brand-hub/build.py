import json, html, shutil, os
OUT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(OUT))
S = json.load(open(f'{OUT}/svgs.json'))
S = {k: v.replace('style="fill:var(--text)" style="stroke:var(--text)"', 'style="fill:var(--text);stroke:var(--text)"') for k, v in S.items()}
shutil.copy(f'{ROOT}/public/brand/tokens.css', f'{OUT}/tokens.css')
e = html.escape

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;600&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@500&display=swap" rel="stylesheet">'

# Chapters and their sub-sections: the sidebar, the tiles and Previous/Next all read this one list.
CH = [
  ('01', 'Logo', 'logo', [('forms', 'Four forms'), ('space', 'Size and space'), ('never', 'Never')]),
  ('02', 'Color', 'color', [('palette', 'The palette'), ('sumi', 'Made from sumi'), ('balance', 'How much of each'), ('pairs', 'What sits on what')]),
  ('03', 'Type', 'type', [('faces', 'Three faces'), ('sizes', 'One size per kind'), ('type-rules', 'Type rules')]),
  ('04', 'Voice', 'voice', [('traits', 'How we sound'), ('tone', 'Tone by place'), ('words', 'Words we own and avoid'), ('house', 'House rules')]),
]
BUILT = {c[2] for c in CH}
VIEW = {c[2]: c[2] for c in CH}

def rgb(hx):
    h = hx.lstrip('#'); return ' / '.join(str(int(h[i:i+2], 16)) for i in (0, 2, 4))

def copybtn(hx):
    return f'<button type="button" class="copy" data-copy="{hx}" aria-label="Copy {hx}"><code>{hx}</code><span class="did" aria-hidden="true">Copied</span></button>'

def topbar(cur):
    links = ''.join(
        (f'<a href="#{VIEW[f]}" data-view="{VIEW[f]}"><span class="n">{n}</span> {e(t)}</a>' if f in BUILT else f'<span class="off" title="Not in this mock-up"><span class="n">{n}</span> {e(t)}</span>')
        for n, t, f, _ in CH)
    return f'''<header class="top"><a class="home" href="#home" aria-label="Brand book home">{S['lockup']}</a>
<nav aria-label="Chapters">{links}</nav></header>'''

PAGE = lambda title, body, script='': f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="claude:search" content="A mock-up of a brand book for Built by Vega, a small studio. A home page with a vermilion block, an at-a-glance summary of logo, colors, fonts and rules, and chapter tiles; chapters for logo, color, type and voice with a sidebar, large swatches, tap-to-copy color codes and use or never examples. Styled like a printed program in soft black and vermilion on warm paper. Also called a brand guide, brand hub or style guide.">{FONTS}<link rel="stylesheet" href="tokens.css"><link rel="stylesheet" href="book.css"></head>
<body>{body}
<div class="sr" aria-live="polite" id="live"></div>
<script>
document.addEventListener('click',ev=>{{const b=ev.target.closest('.copy');if(!b)return;
const v=b.dataset.copy;(navigator.clipboard?navigator.clipboard.writeText(v):Promise.reject()).catch(()=>{{}}).finally(()=>{{
b.classList.add('done');document.getElementById('live').textContent=v+' copied';setTimeout(()=>b.classList.remove('done'),1400)}})}});
{script}
</script></body></html>'''

FOOT = f'''<footer class="foot"><div class="in"><span class="fseal">{S['seal']}</span>
<p class="place">Chicago · New York City</p><p class="meta">Brand book · Version 1 · Dec 11, 2026</p></div></footer>'''

# ---------- Home ----------
PAL = [('Paper', '#FEFCF8', 'var(--bg)'), ('Sumi', '#1C1B1A', 'var(--text)'), ('Shu', '#B03A1F', 'var(--accent)')]
RULES = [
  'Write as “we”, not “I”.',
  'No em dashes, anywhere.',
  'Chicago first, then New York City.',
  'Every <span class="v">V</span> is the upright serif <span class="v">V</span>.',
  'Sumi and shu never touch.',
]
SPEC = {
  'logo': f'<span class="sp-logo">{S["seal"]}</span>',
  'color': '<span class="sp-color"><i style="background:var(--bg)"></i><i style="background:var(--text)"></i><i style="background:var(--accent)"></i></span>',
  'type': '<span class="sp-type">Aa</span>',
  'voice': '<span class="sp-voice">You decide. We do the work.</span>',
}
tiles = ''.join(
  (f'<a class="tile" href="#{VIEW[f]}">' if f in BUILT else '<div class="tile soon">')+
  f'<span class="tn">{n}</span>{SPEC[f]}<span class="tt">{e(t)}</span>'
  f'<span class="ts">{e(" · ".join(s for _, s in subs))}</span>{"<span class=tag>Open chapter</span></a>" if f in BUILT else "<span class=tag>Not in this mock-up</span></div>"}'
  for n, t, f, subs in CH)
STEPS = [
  ('01', 'A conversation', 'Who you serve, what you solve, who else they could pick.'),
  ('02', 'A plan in writing', 'What we will make, by when, and every open decision with its owner.'),
  ('03', 'The build', 'Logo, color, type, words and rules, tested on real pieces before they go live.'),
  ('04', 'The relationship', 'It changes as the business grows, with a dated log of every change.'),
]
home = f'''<div class="view" id="home">
<section class="block"><div class="in">
 <p class="lab">Brand book</p>
 <h1>Ideas, <em>activated.</em></h1>
 <p class="frame">This is our own brand book. A client's book follows the same four steps.</p>
</div></section>

<section class="sec" aria-labelledby="h-glance"><div class="in">
 <h2 id="h-glance">At a glance</h2>
 <div class="glance">
  <div class="g g-logo"><h3>Logo</h3><div class="g-lockup">{S['lockup']}</div><p class="cap">Use the master files. Never redraw, recolor or stretch.</p></div>
  <div class="g g-color"><h3>Color</h3><ul class="mini">{''.join(f'<li><i style="background:{v}"></i><span>{n}</span>{copybtn(hx)}</li>' for n, hx, v in PAL)}</ul><p class="cap">Tap a code to copy it.</p></div>
  <div class="g g-type"><h3>Type</h3><ul class="faces">
   <li><span class="f1">Instrument Serif</span><span class="cap">Headings</span></li>
   <li><span class="f2">Instrument Sans</span><span class="cap">Body and buttons</span></li>
   <li><span class="f3">JetBrains Mono</span><span class="cap">Small labels</span></li></ul></div>
  <div class="g g-rules"><h3>Five rules</h3><ol class="rules">{''.join(f'<li><span>{r}</span></li>' for r in RULES)}</ol></div>
 </div>
</div></section>

<section class="sec" aria-labelledby="h-ch" id="chapters"><div class="in">
 <h2 id="h-ch">The book</h2>
 <div class="tiles">{tiles}</div>
</div></section>

<section class="sec" aria-labelledby="h-steps"><div class="in">
 <h2 id="h-steps">How a client's book is built</h2>
 <ol class="steps">{''.join(f'<li><span class="tn">{n}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for n, t, d in STEPS)}</ol>
 <p class="cta"><a class="btn" href="https://builtbyvega.com/#idea">What's Your Idea?</a></p>
</div></section>
</div>'''

# ---------- Color chapter ----------
def side(cur):
    out = []
    for n, t, f, subs in CH:
        if f == cur:
            items = ''.join(f'<li><a href="#{a}">{e(s)}</a></li>' for a, s in subs)
            out.append(f'<li class="on"><a href="#{VIEW[f]}" aria-current="page"><span class="n">{n}</span> {e(t)}</a><ul>{items}</ul></li>')
        else:
            out.append(f'<li><span class="off"><span class="n">{n}</span> {e(t)}</span></li>' if f not in BUILT else f'<li><a href="#{VIEW[f]}"><span class="n">{n}</span> {e(t)}</a></li>')
    return '<ul class="side">' + ''.join(out) + '</ul>'

MAIN3 = [
  ('Paper', 'Silk, lightened', '#FEFCF8', 'var(--bg)', 'The page, button text and the stamp\'s V. Most of every layout.', None),
  ('Sumi', 'Soft black ink', '#1C1B1A', 'var(--text)', 'Headlines, body text, tags, outlines.', '16.8:1'),
  ('Shu', 'Vermilion', '#B03A1F', 'var(--accent)', 'Buttons, links, labels, the italic word.', '5.9:1'),
]
TINTS = [
  ('Quiet text', 'Sumi at 75%', '#545352', 'var(--muted)', 'Secondary lines and captions.', '7.5:1'),
  ('Field line', 'Sumi at 55%', '#82807E', 'var(--field-line)', 'Form field borders.', '3.8:1'),
  ('Card line', 'Sumi at 28%', '#BFBDBA', 'var(--card-line)', 'Card borders, rules over steps.', None),
  ('Hairline', 'Sumi at 14%', '#DEDCD9', 'var(--line)', 'Rules and the drafting columns.', None),
]
def big(rows):
    return ''.join(f'''<div class="sw"><div class="chip" style="background:{v}"></div><div class="codes">
<h3>{e(n)}</h3><p class="cap">{e(sub)}</p>
<dl><dt>Hex</dt><dd>{copybtn(hx)}</dd><dt>RGB</dt><dd><code>{rgb(hx)}</code></dd>{f"<dt>On paper</dt><dd><code>{cr}</code> contrast</dd>" if cr else ""}</dl>
<p>{e(use).replace("stamp&#x27;s V", "stamp’s <span class=v>V</span>")}</p></div></div>''' for n, sub, hx, v, use, cr in rows)
def small(rows):
    return '<div class="tints">' + ''.join(f'''<div class="tint"><div class="chip" style="background:{v}"></div>
<h3>{e(n)}</h3><p class="cap">{e(sub)}</p>{copybtn(hx)}<p>{e(use)}</p>{f"<p class=cap>{cr} on paper</p>" if cr else ""}</div>''' for n, sub, hx, v, use, cr in rows) + '</div>'

PAIRS = [
  (True, 'pair-btn', '<span class="pbtn">What\'s Your Idea?</span>', 'Paper text on a Shu button.'),
  (True, 'pair-link', '<span>Read <u>how we work</u></span>', 'Shu for links and the italic word, on paper.'),
  (False, 'pair-sumi', '<span>Ideas, <em>activated.</em></span>', 'Shu on sumi. The two buzz where they touch.'),
  (False, 'pair-shu', '<span>Ideas, activated.</span>', 'Sumi text on a Shu field.'),
]
pairs = ''.join(f'<figure class="pair {c}"><div class="demo">{d}</div><figcaption><span class="verdict {"yes" if ok else "no"}">{"Use" if ok else "Never"}</span> {e(t)}</figcaption></figure>' for ok, c, d, t in PAIRS)

def chapter(i, lab, title, inner):
    n, t, vid, subs = CH[i]
    prev = CH[i-1] if i > 0 else None
    nxt = CH[i+1] if i < len(CH)-1 else None
    pl = f'<a class="prev" href="#{prev[2]}"><span class="lab">{prev[0]} · {e(prev[1])}</span><span>Previous</span></a>' if prev else '<a class="prev" href="#home"><span class="lab">Brand book</span><span>Home</span></a>'
    nl = f'<a class="next" href="#{nxt[2]}"><span class="lab">{nxt[0]} · {e(nxt[1])}</span><span>Next</span></a>' if nxt else '<a class="next" href="#home"><span class="lab">Brand book</span><span>Home</span></a>'
    return f'''<div class="view" id="{vid}" data-title="{n} {e(t)} · Built by Vega brand book" hidden><div class="doc">
<aside class="nav-side" aria-label="In this book">
 <details class="m-menu"><summary>Sections</summary>{side(vid)}</details>
 <div class="d-menu">{side(vid)}</div>
</aside>
<div class="page">
 <p class="lab">{n} · {e(t)}</p>
 <h1 class="ch">{title}</h1>
{inner}
 <nav class="pn" aria-label="Previous and next chapter">{pl}{nl}</nav>
 <p class="cap updated">Last updated Dec 11, 2026</p>
</div>
</div></div>'''

color = chapter(1, 'Color', 'Sumi &amp; Shu: three colors, and nothing else.', f''' <p class="lede">The pairing of a Japanese seal: <i>sumi</i>, soft black ink, and <i>shu</i>, vermilion, on a warm silk-white paper. Light only. Every other shade on a page is sumi mixed into the paper, so the palette stays three colors.</p>

 <section id="palette" class="sub"><h2>The palette</h2>{big(MAIN3)}</section>

 <section id="sumi" class="sub"><h2>Made from sumi</h2>
  <p>Not extra colors: sumi mixed into the paper at set strengths, saved as fixed values so contrast never depends on what sits underneath.</p>{small(TINTS)}</section>

 <section id="balance" class="sub"><h2>How much of each</h2>
  <div class="ratio" role="img" aria-label="About 93 percent paper, 5 percent sumi, 2 percent Shu"><span style="flex:93;background:var(--bg)"></span><span style="flex:5;background:var(--text)"></span><span style="flex:2;background:var(--accent)"></span></div>
  <ul class="legend"><li><i style="background:var(--bg)"></i>Paper about 93%</li><li><i style="background:var(--text)"></i>Sumi 5%</li><li><i style="background:var(--accent)"></i>Shu 2%</li></ul>
  <p>Measured on the website. Text pages are mostly paper, and vermilion works because it is rare: buttons, links, the italic word. Social posts, proposal covers and signage use blocks of color instead; there, aim for 60% paper, 30% sumi, 10% vermilion.</p></section>

 <section id="pairs" class="sub"><h2>What sits on what</h2>
  <p>Sumi and shu never sit on each other. Vermilion text goes on paper, vermilion buttons carry paper text, and paper sits between the two.</p>
  <div class="pairs">{pairs}</div></section>

''')

# ---------- Logo chapter ----------
def lt(svg, cls=''):
    return f'<div class="lt {cls}">{svg}</div>'
FORMS = [
  (lt(S['lockup'], 'wide'), 'Lockup', 'Headers, documents, proposals. Smallest: 140 px wide.'),
  (lt(S['seal']), 'Seal', 'Footers, stamps, social avatars.'),
  (lt(S['solid']), 'Solid stamp', 'The coin face and the thank-you stamp.'),
  (lt(S['mark']), 'Mark', 'Under about 64 px, where the ring text can\'t be read.'),
]
NEVER = [
  (lt(S['seal'], 'x-hue'), 'Recolor it outside sumi and shu on paper.'),
  (lt(S['mark'], 'x-stretch'), 'Stretch, squash or rotate it.'),
  (lt(S['mark'], 'x-shadow'), 'Add shadows, glows, gradients or foil.'),
]
logo = chapter(0, 'Logo', 'The Ledger seal: a printer\'s mark with two cities on the ring.', f'''
 <p class="lede">Ring text reads <i>Built by Vega · Chicago · New York City</i>, Chicago first. The <span class="v">V</span> is Instrument Serif italic, thickened. Four forms, one family.</p>
 <section id="forms" class="sub"><h2>Four forms</h2>
  <div class="forms">{''.join(f'<figure class="form{" span2" if name=="Lockup" else ""}">{art}<figcaption><h3>{name}</h3><p class="cap">{e(use)}</p></figcaption></figure>' for art, name, use in FORMS)}</div></section>
 <section id="space" class="sub"><h2>Size and space</h2>
  <div class="space">
   <figure class="clear"><div class="clear-box"><span class="zone">{S['seal']}</span></div><figcaption class="cap">Clear space: a quarter of the seal's width on every side.</figcaption></figure>
   <div class="rulesgrid">
    <div><h3>Clear space</h3><p>Keep at least a quarter of the seal's width clear on every side. Nothing touches the ring.</p></div>
    <div><h3>Smallest sizes</h3><p>Seal and stamp: 64 px or 18 mm. Below that, the mark. Lockup: 140 px wide.</p></div>
    <div class="sizes"><figure><span style="width:140px">{S['lockup']}</span><figcaption class="cap">Lockup, 140 px</figcaption></figure><figure><span style="width:64px">{S['seal']}</span><figcaption class="cap">Seal, 64 px</figcaption></figure><figure><span style="width:32px">{S['mark']}</span><figcaption class="cap">Mark, below that</figcaption></figure></div>
   </div>
  </div></section>
 <section id="never" class="sub"><h2>Never</h2>
  <p>Never redraw it in type or code. Use the master files, on the paper ground only.</p>
  <div class="pairs three">{''.join(f'<figure class="pair">{art}<figcaption><span class="verdict no">Never</span> {e(t)}</figcaption></figure>' for art, t in NEVER)}</div></section>''')

# ---------- Type chapter ----------
SIZES = [
  ('Hero', 'Instrument Serif', 'As large as the screen allows'),
  ('Card titles', 'Instrument Serif', 'About 41 px on desktop'),
  ('Subheads, the motto, the sign-off', 'Instrument Serif', '22 to 28 px, one size per screen'),
  ('Lead line', 'Instrument Sans', '19 px'),
  ('Body', 'Instrument Sans', '17 px'),
  ('Buttons', 'Instrument Sans 600', '16 px'),
  ('Small print', 'Instrument Sans', '14 px'),
  ('Labels, numbers, tags, card links', 'JetBrains Mono 500, uppercase, wide spacing', '12 px, ink or vermilion only'),
]
type_ = chapter(2, 'Type', 'A serif that talks, a sans that works, a mono that labels.', f'''
 <section id="faces" class="sub"><h2>Three faces</h2>
  <div class="spec">
   <div><span class="k">Display · Instrument Serif</span><span class="s1">Ideas, <em>activated.</em></span></div>
   <div><span class="k">Headings · Instrument Serif</span><span class="s2">You see every step.</span></div>
   <div><span class="k">Body · Instrument Sans</span><span class="s3">We combine real-world experience with the latest technology to build your behind-the-scenes team, so you can grow at your own pace.</span></div>
   <div><span class="k">Labels · JetBrains Mono</span><span class="s4">03 / 04 · How we work</span></div>
   <div><span class="k">Place line · Sans 600</span><span class="s5">Chicago · New York City</span></div>
  </div></section>
 <section id="sizes" class="sub"><h2>One size per kind</h2>
  <p>Three fonts, each used one way, and each kind of text has one size.</p>
  <table class="stack"><thead><tr><th>Kind of text</th><th>Face</th><th>Size on the website</th></tr></thead><tbody>
  {''.join(f'<tr><td data-l="Kind">{e(a)}</td><td data-l="Face">{e(b)}</td><td data-l="Size">{e(c)}</td></tr>' for a, b, c in SIZES)}
  </tbody></table></section>
 <section id="type-rules" class="sub"><h2>Type rules</h2>
  <div class="rulesgrid three">
   <div><h3>The <span class="v">V</span> rule</h3><p>Every <span class="v">V</span> is the upright serif <span class="v">V</span>, even inside sans text, to echo the seal.</p></div>
   <div><h3>No bold serif</h3><p>Instrument Serif has regular and italic only. Never fake a bold; use size and italic for emphasis.</p></div>
   <div><h3>Licenses</h3><p>All three faces are free under the SIL Open Font License, served from Google Fonts.</p></div>
  </div></section>''')

# ---------- Voice chapter ----------
VOICE = [
  ('Plain-spoken', 'Short sentences, everyday words, one idea per line.', 'Dumbed down, curt or vague.', 'Four steps, no surprises.'),
  ('On the owner\'s side', 'Written from the owner\'s chair: their goals, their time, their name.', 'Flattery or promises we can\'t keep.', 'You\'re the expert at what you do. We\'re the experts behind it.'),
  ('Honest about AI', 'Says what the tools did and what they got wrong.', 'Hype, fear or jargon.', 'AI made it fast. Judgment made it good.'),
  ('Warm, with an address', 'A real person in two real cities, with a little personality.', 'Folksy, in-jokes or slang.', 'Let\'s find the work you shouldn\'t be doing yourself.'),
]
TONE = [
  ('Website', 'Confident and spare. Headings make a claim; one line backs it up.'),
  ('Proposals', 'Precise. Scope, timeline and what needs the client\'s OK, in writing.'),
  ('Social', 'The loosest we get: opinions, behind-the-scenes, the proof stories. Still "we".'),
  ('Email to a lead', 'One operator to another. Short, one question, no attachments up front.'),
  ('Form and system messages', 'What happened and what comes next. "Thank you. We\'ll be in contact soon."'),
  ('Founder bio', 'About Dan by name, in the third person. The one place for personal detail.'),
]
OWN = [('What\'s Your Idea?', 'The main button everywhere, with the question mark.'), ('Start with this', 'The link on each service that opens the form with that need picked.'), ('Needs your OK', 'What a client sees when something is waiting on them.'), ('Behind-the-scenes team', 'What we are to a client.'), ('Proof of concept', 'A true story that shows the work, not a client result.'), ('<span class="v">V</span>', 'The AI assistant we build in. Named only where it is explained.')]
AVOID = [('I, my', 'We write as "we". Only Dan\'s bio is personal, and it uses his name.'), ('Solutions, leverage, synergy', 'Agency talk that says nothing a client can picture.'), ('Seamless', 'Every build has edge cases, and we say so.'), ('Revolutionary, cutting-edge', 'Hype. We show the work instead.'), ('Automate everything', 'It breaks our first value: nothing goes out without your OK.'), ('Cheap, affordable', 'We sell time back, not low prices. Scope is agreed in writing.')]
HOUSE = [
  'Write as "we". Avoid "I" everywhere except quotes.',
  'No em dashes, anywhere. Use a colon, a comma or a new sentence.',
  'Chicago first, then New York City. Always both, always in that order.',
  '"Ideas, <em>activated.</em>" lives in the hero. "Built by Vega. Run by <span class="v">V</span>." appears only beside <span class="v">V</span>.',
  '<span class="v">V</span> is always the upright serif <span class="v">V</span>, even inside sans text, and is named only where we explain it.',
  'Never invent a result, quote, number, logo or testimonial. A gap gets a marked placeholder.',
  'Digits for numbers ("12 hours", "4 steps"). The ampersand is fine in titles.',
]
voice = chapter(3, 'Voice', 'We sound like a partner across the table.', f'''
 <section id="traits" class="sub"><h2>How we sound</h2>
  <div class="traits">{''.join(f'<div class="trait"><h3>{e(a)}</h3><dl><dt>That means</dt><dd>{e(b)}</dd><dt>It doesn\'t mean</dt><dd>{e(c)}</dd></dl><p class="quote">{e(d)}</p><p class="cap">From the site</p></div>' for a, b, c, d in VOICE)}</div></section>
 <section id="tone" class="sub"><h2>Tone by place</h2>
  <dl class="tone">{''.join(f'<dt>{e(a)}</dt><dd>{e(b)}</dd>' for a, b in TONE)}</dl></section>
 <section id="words" class="sub"><h2>Words we own and avoid</h2>
  <div class="words">
   <div><h3>Words we own</h3><dl>{''.join(f'<dt>{a if a.startswith("<") else e(a)}</dt><dd>{e(b)}</dd>' for a, b in OWN)}</dl></div>
   <div><h3>Words we avoid, and why</h3><dl>{''.join(f'<dt>{e(a)}</dt><dd>{e(b)}</dd>' for a, b in AVOID)}</dl></div>
  </div></section>
 <section id="house" class="sub"><h2>House rules</h2>
  <ol class="rules big">{''.join(f'<li><span>{r}</span></li>' for r in HOUSE)}</ol></section>''')

SPY = '''const subs=[...document.querySelectorAll('.sub')];const io=new IntersectionObserver(es=>{es.forEach(x=>{if(x.isIntersecting){x.target.closest('.view').querySelectorAll('.side .on ul a').forEach(a=>a.toggleAttribute('aria-current',a.hash==='#'+x.target.id))}})},{rootMargin:'-20% 0px -70% 0px'});
subs.forEach(s=>io.observe(s));
document.querySelectorAll('.m-menu a').forEach(a=>a.addEventListener('click',()=>a.closest('details').open=false));'''

ROUTE = '''const views=[...document.querySelectorAll('.view')];const T0=document.title;
function route(){const h=decodeURIComponent(location.hash.slice(1));const el=h?document.getElementById(h):null;
const v=(el&&(el.classList.contains('view')?el:el.closest('.view')))||document.getElementById('home');
views.forEach(x=>x.hidden=x!==v);
document.querySelectorAll('.top nav a').forEach(a=>a.toggleAttribute('aria-current',a.dataset.view===v.id));
document.title=v.dataset.title||T0;
if(!el||el===v)window.scrollTo(0,0);else requestAnimationFrame(()=>el.scrollIntoView());}
addEventListener('hashchange',route);route();'''
open(f'{OUT}/index.html', 'w').write(PAGE('Built by Vega brand book', f'{topbar("")}<main id="main">{home}{logo}{color}{type_}{voice}</main>{FOOT}', SPY + ROUTE))
if os.path.exists(f'{OUT}/color.html'): os.remove(f'{OUT}/color.html')
print('ok')

# ---------- Website copy: public/brand/index.html, served at builtbyvega.com/brand/ ----------
SITE_HEAD = '''<title>Brand book | Built by Vega</title>
<meta name="description" content="Our own brand book: logo, color, type and voice, with the rules we follow. A client's book follows the same four steps.">
<link rel="canonical" href="https://builtbyvega.com/brand/">
<meta name="color-scheme" content="only light">
<meta name="theme-color" content="#FEFCF8">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Built by Vega">
<meta property="og:title" content="Brand book | Built by Vega">
<meta property="og:description" content="Logo, color, type and voice: our own brand book.">
<meta property="og:url" content="https://builtbyvega.com/brand/">
<meta property="og:image" content="https://builtbyvega.com/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Built by Vega logo: the seal with a V and the words Chicago, New York City">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/brand/bbv-favicon-aishu.svg" type="image/svg+xml">
<link rel="icon" href="/brand/bbv-favicon-aishu-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/brand/bbv-seal-light-aishu-180.png">'''
site = open(f'{OUT}/index.html').read()
def swap(a, b):
    global site
    assert site.count(a) == 1, a[:60]
    site = site.replace(a, b)
import re
title_and_meta = re.search(r'<title>.*?</title><meta name="claude:search" content="[^"]*">', site).group(0)
swap(title_and_meta, SITE_HEAD)
swap('<link rel="stylesheet" href="tokens.css"><link rel="stylesheet" href="book.css">',
     '<!-- Brand tokens: an unchanged copy of brand/tokens.css. -->\n<link rel="stylesheet" href="/brand/tokens.css">\n<style>\n' + open(f'{OUT}/book.css').read() + '</style>')
swap('href="https://builtbyvega.com/#idea"', 'href="/#idea"')
swap('<p class="meta">Brand book · Version 1 · Dec 11, 2026</p>', '<p class="meta">Brand book · Version 1 · Dec 11, 2026</p><a class="back" href="/">builtbyvega.com</a>')
swap('<html lang="en">', '<!-- Generated by docs/brand-hub/build.py: edit there, then run it. -->\n<html lang="en">')
site = site.replace(' · Built by Vega brand book"', ' · Brand book | Built by Vega"')
open(f'{ROOT}/public/brand/index.html', 'w').write(site)
print('site ok')
