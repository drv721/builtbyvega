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
  ('01', 'Logo', 'logo.html', [('forms', 'Four forms'), ('space', 'Size and space'), ('never', 'Never')]),
  ('02', 'Color', 'color.html', [('palette', 'The palette'), ('sumi', 'Made from sumi'), ('balance', 'How much of each'), ('pairs', 'What sits on what')]),
  ('03', 'Type', 'type.html', [('faces', 'Three faces'), ('sizes', 'One size per kind'), ('v', 'The V rule')]),
  ('04', 'Voice', 'voice.html', [('traits', 'How we sound'), ('words', 'Words we own and avoid'), ('rules', 'House rules')]),
]
BUILT = {'color.html'}
VIEW = {'color.html': 'color'}  # chapters that exist in this mock-up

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
<title>{e(title)}</title><meta name="claude:search" content="A mock-up of a brand book for Built by Vega, a small studio. A home page with a vermilion block, an at-a-glance summary of logo, colors, fonts and rules, and chapter tiles; a Color chapter with a sidebar, large swatches and tap-to-copy color codes. Styled like a printed program in soft black and vermilion on warm paper. Also called a brand guide, brand hub or style guide.">{FONTS}<link rel="stylesheet" href="tokens.css"><link rel="stylesheet" href="book.css"></head>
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
  'logo.html': f'<span class="sp-logo">{S["seal"]}</span>',
  'color.html': '<span class="sp-color"><i style="background:var(--bg)"></i><i style="background:var(--text)"></i><i style="background:var(--accent)"></i></span>',
  'type.html': '<span class="sp-type">Aa</span>',
  'voice.html': '<span class="sp-voice">You decide. We do the work.</span>',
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

color = f'''<div class="view" id="color" hidden><div class="doc">
<aside class="nav-side" aria-label="In this book">
 <details class="m-menu"><summary>Sections</summary>{side('color.html')}</details>
 <div class="d-menu">{side('color.html')}</div>
</aside>
<div class="page">
 <p class="lab">02 · Color</p>
 <h1 class="ch">Sumi &amp; Shu: three colors, and nothing else.</h1>
 <p class="lede">The pairing of a Japanese seal: <i>sumi</i>, soft black ink, and <i>shu</i>, vermilion, on a warm silk-white paper. Light only. Every other shade on a page is sumi mixed into the paper, so the palette stays three colors.</p>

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

 <nav class="pn" aria-label="Previous and next chapter">
  <span class="prev off"><span class="lab">01 · Logo</span><span>Previous</span></span>
  <span class="next off"><span class="lab">03 · Type</span><span>Next</span></span>
 </nav>
 <p class="cap updated">Last updated Dec 11, 2026</p>
</div>
</div></div>'''

SPY = '''const subs=[...document.querySelectorAll('.sub')];const links=[...document.querySelectorAll('.side .on ul a')];
const io=new IntersectionObserver(es=>{es.forEach(x=>{if(x.isIntersecting){links.forEach(a=>a.toggleAttribute('aria-current',a.hash==='#'+x.target.id))}})},{rootMargin:'-20% 0px -70% 0px'});
subs.forEach(s=>io.observe(s));
document.querySelectorAll('.m-menu a').forEach(a=>a.addEventListener('click',()=>a.closest('details').open=false));'''

ROUTE = '''const views=[...document.querySelectorAll('.view')];
function route(){const h=decodeURIComponent(location.hash.slice(1));const el=h?document.getElementById(h):null;
const v=(el&&(el.classList.contains('view')?el:el.closest('.view')))||document.getElementById('home');
views.forEach(x=>x.hidden=x!==v);
document.querySelectorAll('.top nav a').forEach(a=>a.toggleAttribute('aria-current',a.dataset.view===v.id));
document.title=v.id==='home'?'Built by Vega brand book':'02 Color · Built by Vega brand book';
if(!el||el===v)window.scrollTo(0,0);else requestAnimationFrame(()=>el.scrollIntoView());}
addEventListener('hashchange',route);route();'''
open(f'{OUT}/index.html', 'w').write(PAGE('Built by Vega brand book', f'{topbar("")}<main id="main">{home}{color}</main>{FOOT}', SPY + ROUTE))
if os.path.exists(f'{OUT}/color.html'): os.remove(f'{OUT}/color.html')
print('ok')
