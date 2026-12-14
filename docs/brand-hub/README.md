# Brand book hub: mock-up (Dec 14, 2026)

Working source for the new brand book: a home page (Shu block, at a glance, chapter tiles, how a client's book is built) and chapter pages with a sidebar. All four chapters (Logo, Color, Type, Voice) are built. Not served: it moves to `public/brand/index.html` (live at builtbyvega.com/brand/) after Logo, Type and Voice are built and Daniel reviews the content.

Build: `python3 docs/brand-hub/build.py` writes `index.html` here and copies `public/brand/tokens.css` beside it.
Preview: `python3 -m http.server 8799 --directory docs/brand-hub`, then open http://127.0.0.1:8799/
Test the navigation: `node docs/brand-hub/test-nav.js` with the preview running.

`svgs.json` holds the inline logo SVGs (seal, solid, mark, lockup) in Sumi & Shu.
