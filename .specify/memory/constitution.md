# Blue Monkey GitHub Pages Constitution

## Core Principles

### I. Static-First & Zero-Build Delivery (NON-NEGOTIABLE)

The site **MUST** remain a pure static web presence: HTML, CSS, and minimal vanilla
JavaScript served directly from the repository root by GitHub Pages. It **MUST NOT**
require a backend, database, framework, static-site generator, or build toolchain to
edit, preview, or deploy. Every change **MUST** be previewable with a plain local static
file server and a browser. Core content, fonts, scripts, and styles **MUST** be served
from the site itself with zero external runtime requests and no third-party CDN,
font, icon library, or runtime dependency. Uncompressed core page resources **MUST stay
within the 300 KB budget**. New dependencies or tooling are forbidden unless justified
in the plan and explicitly approved by the project owner.

**Rationale**: A single-page character showcase on GitHub Pages gains no value from
build complexity; zero-build keeps maintenance accessible, deployment deterministic,
and long-term bit-rot risk minimal.

### II. Monochrome Pixel Identity & Original Fictional IP

All rendered visuals **MUST** use only black, white, and gray on a dark monochrome base
with a pixel-art aesthetic. Chromatic colors, chromatic emoji, color-only encoding of
information, light themes, and theme switching are forbidden. All user-visible copy,
metadata, accessibility labels, and alt text **MUST** be in English. The site presents
an **original fictional character IP** — **Blue Monkey**, alias **Programmer Wukong**, a
blue gorilla programmer (working concept: "The Gorilla Programmer"). The site **MUST
NOT** contain real personal identity information, real contact details, third-party
registered character names, or protected visual likenesses from modern copyrighted
works ("Wukong" may draw only on the public-domain classical Monkey King tradition).
The site **MUST NOT** contain forms. The site **MUST NOT** contain any external outbound
links, except exactly one owner-approved recommendation link to MDPro
(`https://github.com/bluewukong/MDPro`) placed in its dedicated English promo block inside
the Manifesto section. That link **MUST** open in a new tab with `target="_blank"` and
`rel="noopener noreferrer"`, carry an accessible English name that discloses the new tab,
describe MDPro accurately without inventing features, and remain the only external `<a>`
link on the site.

**Rationale**: The black-and-white pixel identity and the gorilla-plus-Wukong fictional
persona are the site's core differentiators; keeping the character fictional and the
palette monochrome preserves legal safety and visual coherence. The single MDPro link is
a deliberate, owner-approved real-world recommendation and does not change the fictional
character content or introduce runtime dependencies.

### III. Accessibility & Progressive Enhancement (NON-NEGOTIABLE)

The site **MUST** be usable by keyboard-only users, screen-reader users, and visitors on
viewports from 320px to 1440px+ with 200% zoom. Required baselines: semantic landmarks,
one top-level heading with ordered heading hierarchy, a skip-link, visible focus styles,
WCAG AA contrast (normal text ≥ 4.5:1, large text ≥ 3:1), interactive targets of at
least 44×44 logical pixels, and respect for `prefers-reduced-motion` and forced-colors
modes. All core content and anchor navigation **MUST** remain readable and operable when
JavaScript is disabled or fails. Every interactive feature (mobile menu, Somersault
Cloud easter egg) **MUST** be a progressive enhancement with a no-script fallback and a
state change announced to assistive technology.

**Rationale**: Accessibility is a core requirement of the public-facing site, not an
afterthought; graceful degradation ensures the page works on constrained devices and
networks.

### IV. Privacy, Minimalism & Performance by Default

The site **MUST NOT** collect, persist, transmit, or track visitor data: no cookies,
no local/session storage, no forms, no analytics, no third-party embeds, and no automatic
network requests triggered by interactions (an explicit click on the single owner-approved
MDPro recommendation link is ordinary navigation and the sole exception). Easter-egg state
and any other interactive state **MUST** be ephemeral and reset on reload. Performance and
discoverability are gated: local quality audits (Lighthouse-equivalent) **MUST** score each
of Performance, Accessibility, Best Practices, and SEO at 90 or above on both mobile and
desktop emulation; browser console errors **MUST** be zero; SEO and sharing metadata
**MUST** describe the new site in English and point only to the site itself. Scope is YAGNI:
only the single-page intro, its one lightweight easter egg, and the single MDPro
recommendation block are in scope.

**Rationale**: A privacy-respecting, fast, minimal site lowers hosting cost, reduces
attack surface, and protects the "purely fictional" boundary.

### V. Spec-Driven Development & Human Gates (NON-NEGOTIABLE)

Every non-trivial change **MUST** follow the Spec Kit flow in order: assess → specify →
clarify → plan → tasks → analyze → implement. All SDD artifacts (assess reports, spec,
checklists, plan, tasks, analysis, implementation notes) **MUST** be version-controlled
Markdown files stored under `.specify/`. Each stage **MUST** end with a human
confirmation gate (GATE-0 through GATE-6); the workflow **MUST NOT** advance
automatically. When clarify or analyze reveals ambiguity, conflict, or omission, the
spec (or plan) **MUST** be corrected and re-validated before any code is written.
`tasks.md` **MUST** mark parallelizable tasks with `[P]`, state dependencies explicitly,
and give target file paths. Implementation **MUST NOT** begin until the analyze gate
records zero unresolved critical issues. The project constitution supersedes all other
practices, and gate status **MUST** be recorded in `.specify/assess/README.md`.

**Rationale**: The project doubles as an exercise in disciplined SDD; traceable,
gate-controlled artifacts prevent drift between decisions and delivered code.

## Technology Stack & Delivery Constraints

- **Stack**: HTML5, CSS3 (custom properties, Grid/Flexbox, logical properties), and
  minimal vanilla JavaScript. No frameworks, no SSG/CMS, no npm runtime dependencies;
  optional local-quality tooling only. Visual assets are monochrome typography, CSS
  pixel art, or inline SVG. System monospace font stack only.
- **Hosting**: GitHub Pages user site at `https://bluewukong.github.io/` served from the
  `main` branch repository root over HTTPS. Repository visibility and the Pages toggle
  are owner-performed platform settings. No custom domain, no custom 404 page, no
  search, no PWA, no blog, no multi-page routes.
- **Repository layout**: `index.html`, `style.css`, optional `favicon`/asset files, and
  `README.md` at the repository root; `.specify/` and `.opencode/` are tracked in git.
  The active feature lives at `.specify/specs/001-gorilla-programmer-site/`.
- **Tooling baseline**: Spec Kit CLI 1.4.5, integration `opencode`, script runtime `py`,
  sequential feature numbering; no `.specify/extensions.yml` hooks registered.
- **Content boundaries**: English-only UI; humor-first tone (approximately 60% playful,
  40% substance); all copy finalized as a content specification in the plan stage, with
  zero placeholder text (such as "Lorem ipsum" or TBD markers) allowed at delivery. Brand terms are fixed:
  "Blue Monkey" (primary title), "Programmer Wukong" (alias), "gorilla" (species). The
  MDPro recommendation block inside Manifesto is the only real-world product reference and
  the only external link allowed on the site (owner change request CR-001, 2026-12-26).
- **Explicit non-goals**: backend services, forms, comments, login, payments, ads,
  analytics, multi-language, theme toggle, multi-page sites, small games, external links
  other than the single owner-approved MDPro recommendation link, real personal data
  disclosure.

## Development Workflow & Quality Gates

1. **Gate sequence**: GATE-0 Assess approval → GATE-1 Specify confirmation → GATE-2
   Clarify confirmation → GATE-3 Plan confirmation → GATE-4 Tasks confirmation →
   GATE-5 Analyze confirmation (all critical issues resolved) → GATE-6 Implement
   acceptance. Each gate requires explicit human approval recorded in
   `.specify/assess/README.md`; the agent **MUST** pause after completing each stage.
2. **Artifact requirements**: Every stage writes version-controlled Markdown under
   `.specify/`. Stage outputs include assess intake/research/problem/concept/decision,
   `spec.md` + `checklists/requirements.md`, `clarify-report.md`, `plan.md` +
   `research.md` + supporting design docs, `tasks.md`, and `analysis.md`.
3. **Clarification discipline**: At most one question at a time in clarify, maximum five
   per session; every accepted answer is appended to the `Clarifications` section of
   `spec.md` and propagated to the affected requirements, scenarios, entities, success
   criteria, and assumptions before the next step.
4. **Task discipline**: `tasks.md` uses `- [ ] T### [P?] [Story] description (path)`
   format; `[P]` is used only for tasks with no dependency conflicts; dependencies and
   target file paths are explicit; tasks are grouped by user story and priority.
5. **Verification requirements** (see `quickstart.md` for exact commands):
   HTML validity; zero broken internal anchors; exactly one external `<a>` link (MDPro,
   with approved URL, `target="_blank"`, `rel="noopener noreferrer"`, accessible English
   name) and zero other external links; zero external runtime resources/requests; zero
   Chinese characters in rendered UI/metadata; grayscale-only palette check; responsive
   checks at 320/375/768/1280/1440 logical px; keyboard and automated accessibility audit
   with zero critical/serious violations; quality audit ≥90 in all four categories on
   mobile and desktop; JS-disabled readability; zero console errors; copied content matches
   the approved content specification; no leftover Trae Solo tutorial content or anchors.
6. **Deployment**: Only after GATE-6 approval. The owner makes the repository public
   (or confirms the plan supports private Pages) and enables Pages for `main` / root.
   Acceptance verifies HTTPS 200, the new English title/h1, and zero old tutorial
   headings; if the platform settings are not yet done, that criterion is recorded as
   blocked rather than passed.

## Governance

- This constitution is the supreme authority for the project and supersedes all other
  practices, templates, and conversational instructions where they conflict.
- **Amendments**: Proposed changes **MUST** be documented with rationale, approved by
  the project owner, recorded in the Sync Impact Report during review, and reflected in
  the version line. The HTML Sync Impact Report comment is temporary and **MUST** be
  removed before the amended constitution is committed.
- **Versioning**: Semantic versioning — MAJOR for incompatible principle removals or
  redefinitions, MINOR for new principles or materially expanded guidance, PATCH for
  clarifications and non-semantic refinements. Dates use ISO `YYYY-MM-DD`.
- **Compliance review**: Every gate review and the analyze stage **MUST** verify
  compliance with all five principles; any deviation **MUST** be recorded as a finding,
  remediated in the spec/plan, and re-checked before implementation proceeds. All
  justified complexity is documented; unapproved scope expansion is rejected.
- **Runtime guidance**: Feature-level decisions live in
  `.specify/specs/001-gorilla-programmer-site/`; stage status lives in
  `.specify/assess/README.md`; this constitution governs across features.

**Version**: 1.1.0 | **Ratified**: 2026-12-26 | **Last Amended**: 2026-12-26
