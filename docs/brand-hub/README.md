# Brand book hub: mock-up (Dec 14, 2026)

Working source for the new brand book: a home page (Shu block, at a glance, chapter tiles, how a client's book is built) and chapter pages with a sidebar. All four chapters (Logo, Color, Type, Voice) are built and reviewed (Daniel, Dec 14). `build.py` writes two copies: `index.html` here (the mock-up, also the private claude.ai link) and `public/brand/index.html`, the website copy served at builtbyvega.com/brand/ (styles inline, site head tags, form button to /#idea). Edit `build.py`, run it, commit both.

Build: `python3 docs/brand-hub/build.py` writes `index.html` here and copies `public/brand/tokens.css` beside it.
Preview: `python3 -m http.server 8799 --directory docs/brand-hub`, then open http://127.0.0.1:8799/
Test the navigation: `node docs/brand-hub/test-nav.js` with the preview running.

`svgs.json` holds the inline logo SVGs (seal, solid, mark, lockup) in Sumi & Shu.
