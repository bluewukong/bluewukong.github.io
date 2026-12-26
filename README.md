# Blue Monkey — Programmer Wukong

A single-page, monochrome pixel-art profile site for a **fictional** character: **Blue Monkey**,
also known as **Programmer Wukong**, a blue gorilla programmer.

- Live site (after GitHub Pages is enabled): <https://bluewukong.github.io/>
- All character names, projects, locations, and contact entries on the page are fiction.
- The site is 100% static: no backend, no tracking, no cookies, no forms, and zero external runtime
  resources. The only external link is the single owner-approved MDPro recommendation in the
  Manifesto section (<https://github.com/bluewukong/MDPro>, opens in a new tab).

## Highlights

- Strict **black / white / gray** dark monochrome palette with a pixel-art aesthetic.
- **English-only** interface copy and sharing metadata.
- Semantic, keyboard-friendly, WCAG AA contrast, reduced-motion and forced-colors support.
- Works without JavaScript: navigation and content stay readable; the Somersault Cloud
  remains a native in-page anchor.
- One lightweight easter egg: the footer **Somersault Cloud** (returns to top, shows a quip,
  and counts somersaults for the current page session only; refresh resets it).
- A playful **MDPro recommendation** block at the end of the Manifesto section: "Even a Gorilla
  Has to Read the Docs" — check out MDPro, a read-only Markdown reader for the AI coding era, at
  <https://github.com/bluewukong/MDPro> (the site's sole external link; opens in a new tab).
- Zero runtime dependencies, zero build step, zero automatic/external network requests.

## Local preview

From the repository root:

```powershell
python -m http.server 8000
```

Open <http://localhost:8000/> in a modern browser. No installation or build step is required.

## Verification

Run the zero-dependency static checks (Python 3 standard library only):

```powershell
python scripts/verify-site.py
```

The script validates structure and anchors, the single allowed MDPro external link (exact URL,
`target="_blank"`, `rel="noopener noreferrer"`, new-tab hint) and zero other external links/forms,
English-only copy, grayscale colors, core resource budget (<= 300 KiB), content hooks/counts,
share metadata, the MDPro promo block, and the Somersault Cloud initial state. Exit code `0`
means all checks passed.

Browser-based checks (keyboard flow, five viewport widths, JS disabled, reduced motion,
Lighthouse scores, manual grayscale spot-check) and the full SC-001 ~ SC-012 acceptance
matrix are documented in
[`.specify/specs/001-gorilla-programmer-site/quickstart.md`](.specify/specs/001-gorilla-programmer-site/quickstart.md).

## File map

| Path | Purpose |
|------|---------|
| `index.html` | Single-page site (Hero, About, Skills, Works, Manifesto, Habitat, Footer) |
| `style.css` | Monochrome design tokens, pixel layout, responsive and accessibility rules |
| `app.js` | Progressive enhancement: mobile menu and Somersault Cloud easter egg |
| `favicon.svg` | Monochrome pixel gorilla head favicon |
| `.nojekyll` | Tells GitHub Pages to serve the static files without Jekyll processing |
| `scripts/verify-site.py` | Standard-library static verification script |
| `.specify/` | Spec-Driven Development artifacts (constitution, assess, spec, plan, tasks, quickstart, analysis) |

## Deployment (GitHub Pages)

1. Make this repository **public** (or confirm your GitHub plan supports Pages for private
   repositories).
2. In GitHub: **Settings -> Pages -> Build and deployment**.
3. Set **Source** to **Deploy from a branch**, branch `main`, folder `/ (root)`.
4. Save; GitHub Pages serves the site over HTTPS at <https://bluewukong.github.io/>.
5. Verify online: `curl.exe -I https://bluewukong.github.io/` should return HTTP 200, and the
   page `<title>` / `<h1>` should be the new site content.

The `.nojekyll` marker keeps deployment as pure static files.

## Editing content

The authoritative English copy lives in
[`.specify/specs/001-gorilla-programmer-site/content-spec.md`](.specify/specs/001-gorilla-programmer-site/content-spec.md).
When changing visible copy:

1. Update `content-spec.md` first (keep the terminology: `Blue Monkey`, `Programmer Wukong`, `gorilla`).
2. Mirror the exact text in `index.html`.
3. Re-run `python scripts/verify-site.py`.

All visible copy must remain English, strictly grayscale, with no forms, no real personal
information, and no external links other than the single approved MDPro recommendation link in
the Manifesto section (`content-spec.md` §7.2).

## Project governance

This project follows the Spec Kit SDD workflow: assess -> specify -> clarify -> plan -> tasks ->
analyze -> implement, with human gates recorded in
[`.specify/assess/README.md`](.specify/assess/README.md) and principles defined in
[`.specify/memory/constitution.md`](.specify/memory/constitution.md).
