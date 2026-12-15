# Vita Addelia, portfolio

Static site: plain HTML, CSS and JavaScript, no install or build step needed to deploy.
Vercel publishes this folder as it is (`vercel.json` turns on clean URLs). `_build/` and this README are not published (see `.vercelignore`).

## Run it on your computer

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000. Opening `index.html` by double-clicking also works for most pages.

## Change it

| What | Where |
|---|---|
| Layout and look | `css/style.css` |
| Interactions (avatar, menu, filters, gallery) | `js/main.js` |
| Texts on home, about, works, writing, contact | top of `_build/build.py` (`SITE`, `WORK`, `IMPACT`, `EXPERIENCE`, `TESTIMONIALS`...) |
| Case studies, articles, résumé | `_build/source/*.html` (DSCommerce: `_build/theme/pages/case-study-dscommerce.html`) |
| Look of case studies and articles | `_build/theme/content-theme.css` |
| Home page logos | `_build/theme/logos/` |
| Avatar frames | `_build/theme/avatar/` (names are listed in `_build/avatar-prompts.md`) |

After changing anything in `_build/`, rebuild the pages (needs Python 3, plus `cwebp` and `ffmpeg` for the avatar and icons):

```bash
python3 _build/build.py
```

Then commit and push; Vercel redeploys.
