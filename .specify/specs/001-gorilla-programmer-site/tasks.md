# Tasks: Blue Monkey — Programmer Wukong Profile Site

**Input**: Design documents from `.specify/specs/001-gorilla-programmer-site/`

**Prerequisites**: `plan.md` (required), `spec.md` (user stories), `research.md`, `data-model.md`, `contracts/ui-contract.md`, `content-spec.md`, `quickstart.md`

**Tests**: TDD / unit-test framework is **NOT** requested by the spec. Verification is mandatory via `scripts/verify-site.py` and the `quickstart.md` acceptance scenarios (recorded in `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`); no test framework tasks are generated.

**Organization**: Tasks are grouped by user story (US1 → US2 → US3 → US4) to enable independent implementation and validation of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies on incomplete tasks)
- **[Story]**: Which user story this task belongs to (`US1`, `US2`, `US3`, `US4`); Setup, Foundational and Polish tasks have NO story label
- Every task includes exact target file paths (repo-root-relative)
- Canonical constraints live in `data-model.md`; constrained fields are cited explicitly as `data-model.md Entity.field` instead of restated

## Path Conventions

- Single static page project at repository root: `index.html`, `style.css`, `app.js`, `favicon.svg`, `.nojekyll`, `README.md`, `scripts/verify-site.py`
- SDD artifacts: `.specify/specs/001-gorilla-programmer-site/` (never modify site copy from there; site must match `content-spec.md`)
- Verification evidence: `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Prepare the repository baseline for the static site implementation.

- [X] T001 [P] Create the empty `.nojekyll` marker file at repository root to bypass GitHub Pages Jekyll processing (path: `.nojekyll`)
- [X] T002 [P] Record pre-implementation baseline in `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`: current old-tutorial markers (`Trae Solo`, old anchors `#intro/#setup/#basic/#advanced/#agent/#mcp/#examples`), content-spec review sign-off reference, and acceptance evidence template from `quickstart.md` §6 (path: `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Shared design tokens, semantic document shell, inline monochrome SVG sprite, and base header/navigation styles that ALL user stories depend on.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T003 [P] Implement grayscale design system and base layer in `style.css`: `:root` grayscale tokens from `research.md` D-02 (all colors R=G=B), reset, fluid system monospace typography (`clamp()`), container/section layout primitives, `:focus-visible` ring, `.skip-link` hidden-until-focus, `scroll-padding-top` for sticky header, `@media (prefers-reduced-motion: no-preference)` smooth-scroll gate, `prefers-reduced-motion: reduce` and `forced-colors: active` base rules, `overflow-wrap: anywhere` safety, ≥44×44 target base (path: `style.css`)
- [X] T004 [P] Create semantic document skeleton in `index.html`: `<!DOCTYPE html>`, `<html lang="en">`, `<head>` with charset/viewport/final English `<title>` from `content-spec.md` §2, `style.css` link, `<script src="app.js" defer></script>`; `<body>` with skip link `href="#main-content"`, `<header class="site-header">` containing brand `<a href="#home" aria-label="Blue Monkey — home">` ("BLUE MONKEY" + `<svg aria-hidden="true" focusable="false"><use href="#px-gorilla"></use></svg>`; symbol defined by T005, icon renders only after T005 completes), `<button class="nav-toggle" type="button" hidden aria-controls="primary-nav" aria-expanded="false" aria-label="Toggle navigation menu">Menu</button>`, `<nav id="primary-nav" aria-label="Primary">` with exactly 6 anchor links (`#home` `#about` `#skills` `#works` `#manifesto` `#habitat`), and `<main id="main-content" tabindex="-1"></main>`; enforce `data-model.md Site.htmlLang, Site.title, Site.landmarks, Site.navItems, Section.key, Section.id, CharacterPersona.primaryTitle` (path: `index.html`)
- [X] T005 Add hidden inline monochrome SVG symbol sprite at top of `<body>` in `index.html` defining `#px-gorilla`, `#px-banana`, `#px-cloud`, `#px-staff` using `<rect>` pixel grids, `shape-rendering="crispEdges"`, `fill="currentColor"`, wrapper `aria-hidden="true" focusable="false"`; no external assets or color emoji; must render without JS (depends on T004; path: `index.html`)
- [X] T006 Implement sticky header, brand mark, navigation layout and progressive-enhancement menu styles in `style.css`: desktop horizontal 6-link nav, mobile collapsed mode ONLY under `html.js` (`html.js .nav-toggle` visible, `html.js .nav-list` hidden unless `.is-open`), default no-JS mobile nav always visible, visible focus/hover states, ≥44×44 targets, `min-width: 48rem` breakpoint (depends on T003, T004; path: `style.css`)

**Checkpoint**: Foundation ready — user story implementation can now begin (in priority order; US1/US2 both P1).

---

## Phase 3: User Story 1 - 首访 5 秒认识「Blue Monkey, Programmer Wukong」 (Priority: P1) 🎯 MVP

**Goal**: 首屏 Hero 与 About 让访客在 5 秒内认出原创虚构角色 Blue Monkey / Programmer Wukong，并读到虚构声明与 3 个性格标签。

**Independent Test**: 打开本地根路径，在 320px 与桌面宽度检查 Hero 具备主称号、别名、Slogan、单色像素大猩猩标识、两个 CTA、4 条 quick facts；About 含 3 段英文与恰好 3 个 `[data-persona-tag]`；无 JS 仍可读；无旧教程内容；5 人首访测试 ≥4 人复述角色身份（SC-001）。

### Implementation for User Story 1

- [X] T007 [US1] Build Hero `<section id="home" aria-labelledby="home-title">` in `index.html` with eyebrow label, unique `<h1 id="home-title">Blue Monkey</h1>`, alias "Programmer Wukong", Slogan, intro sentence, primary CTA `#about` ("Explore the Grove") and secondary CTA `#habitat` ("Find My Habitat"), pixel gorilla figure (`<use href="#px-gorilla">` with `role="img"` and English `aria-label`), and 4-item `<dl>` quick facts — copy exactly from `content-spec.md` §3; enforce `data-model.md CharacterPersona.primaryTitle, CharacterPersona.alias, CharacterPersona.species, CharacterPersona.slogan, CharacterPersona.visualAltLabel, Section.heading, Section.label, Section.order, Site.structure` (depends on T004, T005; path: `index.html`)
- [X] T008 [US1] Build About `<section id="about" aria-labelledby="about-title">` in `index.html` immediately after Hero: label, `<h2 id="about-title">Meet the Gorilla Behind the Keyboard</h2>`, 3 English paragraphs including the fictional statement, and exactly 3 `<li data-persona-tag>` tags — copy exactly from `content-spec.md` §4; enforce `data-model.md CharacterPersona.fictional, CharacterPersona.personaTags, CharacterPersona.ipGuardrails, Section.id, Section.heading, Section.order, Site.structure` (depends on T007; path: `index.html`)
- [X] T009 [US1] Implement Hero styles in `style.css`: responsive two-column/asymmetric hero grid, fluid `clamp()` display `h1`, alias/slogan/intro hierarchy, pixel-bordered CTA buttons (≥44×44, inverted `#f7f7f7`/`#0a0a0a` primary, outlined secondary), monochrome pixel portrait sizing, quick-facts `<dl>` grid; grayscale tokens only (depends on T003, T007; path: `style.css`)
- [X] T010 [US1] Implement About styles in `style.css`: readable measure (~65ch), paragraph rhythm, 3 persona tags as uppercase pixel badges with borders, fictional statement emphasis; responsive stacking at narrow widths; grayscale tokens only (depends on T003, T008; path: `style.css`)
- [X] T011 [US1] Validate US1 independently per `quickstart.md` §4.1 and Hero/About parts of §4.2/§4.4/§4.6: run 5-person 5-second test (≥4 recall Blue Monkey/Programmer Wukong + gorilla programmer), check 320/375/768/1280/1440 widths, no-JS readability, keyboard/reduced-motion sanity; record results in `.specify/specs/001-gorilla-programmer-site/implementation-notes.md` (depends on T009, T010; paths: `index.html`, `style.css`, `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`)

**Checkpoint**: User Story 1 fully functional and testable independently (MVP scope).

---

## Phase 4: User Story 2 - 浏览技能、作品、信条与栖息地 (Priority: P1)

**Goal**: 访客通过顶部导航 1 次点击到达 Skills / Works / Manifesto / Habitat，看到 3 类 12 项技能、4 张无外链虚构项目卡、5 条信条、4 条纯文本栖息地条目；移动菜单键盘可用；无 JS 全部可读。

**Independent Test**: 在任意滚动位置点击 6 个导航项，目标标题不被顶栏遮挡；核对 Skills/Works/Manifesto/Habitat 数量与文案（content-spec §5–§8）；Works/Habitat 无任何链接/URL；375px 下 Tab→Menu→Enter 展开→Escape 关闭；禁用 JS 后内容与锚点可用。

### Implementation for User Story 2

- [X] T012 [P] [US2] Implement mobile menu progressive enhancement in `app.js`: on load add `js` class to `document.documentElement`, reveal `#primary-nav` toggle button by removing `hidden`; click toggles `.is-open` and `aria-expanded`; `Escape` closes menu and returns focus to toggle; clicking a nav link closes menu; no storage/network APIs; per `contracts/ui-contract.md` §3.2 (depends on T004, T006; path: `app.js`)
- [X] T013 [US2] Build Skills `<section id="skills" aria-labelledby="skills-title">` in `index.html` after About: label, `<h2 id="skills-title">The Skills Grove</h2>`, intro, 3 category blocks (`data-skill-category`, `<h3>`) with 12 `[data-skill-item]` entries (`data-banana-tier` 1–5), each showing 5 inline `#px-banana` icons (filled/empty by tier, `aria-hidden="true" focusable="false"`) plus visible text `N / 5 bananas` — copy exactly from `content-spec.md` §5; enforce `data-model.md SkillCategory.name, SkillCategory.items, SkillItem.name, SkillItem.bananaTier, SkillItem.ratingText, Section.id, Section.heading, Section.order, Site.structure` (depends on T008; path: `index.html`)
- [X] T014 [US2] Build Works `<section id="works" aria-labelledby="works-title">` in `index.html` after Skills: label, `<h2 id="works-title">Fictional Projects from the Grove</h2>`, intro, 4 `<article data-project-card>` cards each with `<h3>`, 1–2 sentence blurb, 3 tags, and a plain-text non-link status `<span>` "Fictional — coming soon" — no `<a>`/`href`/URL/button inside cards; copy exactly from `content-spec.md` §6; enforce `data-model.md ProjectCard.name, ProjectCard.blurb, ProjectCard.tags, ProjectCard.statusLabel, Section.id, Section.heading, Section.order, Site.structure` (depends on T013; path: `index.html`)
- [X] T015 [US2] Build Manifesto and Habitat `<section>` blocks in `index.html` after Works: Manifesto (`id="manifesto"`, `<h2 id="manifesto-title">The Gorilla Coding Laws</h2>`, intro, `<ol>` with 5 `<li data-law>`); Habitat (`id="habitat"`, `<h2 id="habitat-title">The Habitat</h2>`, intro, `<dl>` with 4 `[data-habitat-entry]` plain-text entries) — Habitat/Works subtree has zero links, URLs, emails, forms; copy exactly from `content-spec.md` §7–§8; enforce `data-model.md ManifestoLaw.index, ManifestoLaw.text, HabitatEntry.label, HabitatEntry.value, Section.id, Section.heading, Section.order, Site.structure` (depends on T014; path: `index.html`)
- [X] T016 [US2] Implement CSS in `style.css` for Skills (responsive category grid, banana tier icons + `N / 5 bananas` labels), Works (pixel-border project cards, tag chips, muted status badge), Manifesto (numbered law list with pixel staff/rule accents), Habitat (definition-list terminal rows, fiction annotation), and smooth anchor scroll under reduced-motion gate; grayscale tokens only, long-word wrapping, no horizontal overflow (depends on T009, T010, T013, T014, T015; path: `style.css`)
- [X] T017 [US2] Validate US2 independently per `quickstart.md` §4.2/§4.4/§4.5/§4.6: nav 1-click reach with heading not obscured in 5 viewports, content counts/copy vs `content-spec.md` §5–§8, zero external links/URLs in Works/Habitat, 375px keyboard menu (`aria-expanded`, Escape focus return), JS-disabled navigation and readability; record results in `.specify/specs/001-gorilla-programmer-site/implementation-notes.md` (depends on T012, T016; paths: `index.html`, `style.css`, `app.js`, `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`)

**Checkpoint**: User Stories 1 AND 2 both functional and independently testable (full P1 MVP).

---

## Phase 5: User Story 3 - 分享链接得体、随时随地上线可达 (Priority: P2)

**Goal**: 页面提供英文分享元数据与黑白灰 favicon；在五档视口、键盘/辅助技术、减弱动态效果、强制颜色、200% 缩放下可用；可发布到 `https://bluewukong.github.io/` 并通过 HTTPS 200 验收（SC-011，负责人未完成平台设置时记 blocked）。

**Independent Test**: 查看 `index.html` `<head>` 元数据与 `favicon.svg` 颜色；键盘全流程与地标/标题层级巡检；五档视口无横向滚动；200% 缩放不破版；Lighthouse 四项 ≥90；线上可用时 `curl -I https://bluewukong.github.io/` 返回 200 且标题为新站内容、旧教程为 0。

### Implementation for User Story 3

- [X] T018 [P] [US3] Create `favicon.svg` grayscale pixel gorilla head on a 16×16 grid (`viewBox="0 0 16 16"`, `shape-rendering="crispEdges"`), using ONLY the approved grayscale palette (`#0a0a0a`/`#2e2e2e`/`#8a8a8a`/`#c7c7c7`/`#f7f7f7`/`#ffffff`, R=G=B), no text/emoji/external references (independent file; path: `favicon.svg`)
- [X] T019 [US3] Complete `<head>` metadata in `index.html`: `meta description` (≤160 chars), `link rel="canonical"` to `https://bluewukong.github.io/`, Open Graph (`og:type=website`, `og:url`, `og:site_name`, `og:title`, `og:description`), Twitter (`twitter:card=summary`, `twitter:title`, `twitter:description`), `meta name="theme-color" content="#0a0a0a"`, `link rel="icon" href="favicon.svg" type="image/svg+xml"`; no `og:image`; no other external URL text/resources — copy exactly from `content-spec.md` §2; enforce `data-model.md ShareMetadata.canonical, ShareMetadata.og:type, ShareMetadata.og:url, ShareMetadata.og:site_name, ShareMetadata.og:title, ShareMetadata.og:description, ShareMetadata.twitter:card, ShareMetadata.twitter:title, ShareMetadata.twitter:description, ShareMetadata.theme-color, ShareMetadata.favicon, ShareMetadata.og:image, Site.title, Site.metaDescription` (depends on T004; path: `index.html`)
- [X] T020 [US3] Audit and fix accessibility markup in `index.html` per `contracts/ui-contract.md` §2/§6: verify single `h1`, ordered `h2`→`h3`, `aria-labelledby` on all sections, skip link, landmarks, decorative icons `aria-hidden="true" focusable="false"`, brand/toggle accessible names, figure `role="img"` + English label, and landmark/label consistency; fix any issues found (depends on T019; path: `index.html`)
- [X] T021 [US3] Refine responsive, pixel-art baseline and accessibility CSS in `style.css`: 320/375/768/1280/1440 logical-px layouts with zero horizontal scroll, 200% zoom tolerance, long-word wrapping, `@media (prefers-reduced-motion: reduce)` disabling all transitions/animations/smooth scroll, `@media (forced-colors: active)` visible borders/focus, ≥44×44 interactive targets audit/fix, focus-visible contrast audit; pixel-art baseline per `contracts/ui-contract.md` §6 (integer-grid crispEdges SVGs, right-angle/hard-edge borders, hard offset shadows only, no blur shadows/gradients, monospace headings/UI); grayscale tokens only (depends on T016; path: `style.css`)
- [X] T022 [US3] Validate US3 locally per `quickstart.md` §4.5/§4.6/§4.7/§4.8: head metadata vs `content-spec.md` §2, favicon grayscale check, keyboard + skip link + AT landmark/heading/live-region checks, five viewports, 200% zoom, reduced-motion/forced-colors, Lighthouse Mobile & Desktop four categories ≥90 (export/store report references), console errors 0; SC-004 rendered grayscale spot-check and pixel-art baseline check per `contracts/ui-contract.md` §6/`quickstart.md` §4.8; record results incl. scores in `.specify/specs/001-gorilla-programmer-site/implementation-notes.md` (depends on T018, T020, T021; paths: `index.html`, `style.css`, `favicon.svg`, `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`)
- [X] T023 [US3] Run GitHub Pages deployment verification per `quickstart.md` §5 once owner enables Pages (or confirm public repo): `curl -I https://bluewukong.github.io/` expects HTTPS HTTP 200; fetch HTML and assert new `<title>`/`<h1>`, `Programmer Wukong` present, `Trae Solo` and old anchors absent, no external resource requests; if owner platform settings are not ready, record SC-011 as **blocked** with reason in `.specify/specs/001-gorilla-programmer-site/implementation-notes.md` (depends on T022 and owner platform settings; path: `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`)

**Checkpoint**: User Story 3 metadata/a11y/share readiness verified; live status recorded (passed or blocked).

---

## Phase 6: User Story 4 - 乘上唯一的筋斗云彩蛋返回顶部 (Priority: P3)

**Goal**: 页脚唯一彩蛋“筋斗云（Somersault Cloud）”激活后返回顶部、显示 `pickQuip(count)` 英文俏皮台词并会话内计数 +1；键盘/触屏/鼠标可用；`aria-live` 播报；reduced-motion 即时跳转；无 JS 为原生锚点；无存储无网络；刷新重置。

**Independent Test**: 在页脚以鼠标/触屏/键盘触发，验证回到顶部、计数 1、台词 `10,800 li in one leap!`；连击 2–6 验证台词规则；顶部触发稳定；刷新计数归 0 且无 Cookie/Storage/网络写入；reduced-motion 即时跳转；禁用 JS 时原生锚点回顶；5 名测试者中 ≥3 名 2 分钟内发现（SC-010）。

### Implementation for User Story 4

- [X] T024 [US4] Build `<footer id="footer">` in `index.html` after `</main>`: copyright sentence, sole Somersault Cloud trigger `<a id="cloud-egg" class="cloud-egg" href="#home" aria-label="Ride the Somersault Cloud back to top (easter egg)">` containing `#px-cloud` decorative icon and visible text "Somersault Cloud ↑", counter `Somersaults: <span id="cloud-count">0</span>`, and `<p id="cloud-quip" class="cloud-egg__quip" role="status" aria-live="polite"></p>` (initially empty) — copy exactly from `content-spec.md` §9; enforce `data-model.md SomersaultEgg.trigger, SomersaultEgg.counter, SomersaultEgg.liveRegion, Section.key, Section.id` (depends on T020; path: `index.html`)
- [X] T025 [US4] Implement Somersault Cloud behavior in `app.js`: pure `pickQuip(count)` implementing exact ordered rules from `content-spec.md` §9.1 / `data-model.md SomersaultEgg.quipSelection` (72 → 10 → 5 → 1 → rotation `(count - 2) % 4`); click handler calls `preventDefault()`, increments in-memory `count`, sets `#cloud-count` to decimal count and `#cloud-quip` to `pickQuip(count)` (text persists until next trigger or reload; no auto-hide timeout), scrolls to top (`behavior: 'auto'` when `prefers-reduced-motion: reduce` matches else `'smooth'`), optionally clears hash with `history.replaceState`; no Cookie/Storage/network; stable when already at top or rapid-clicked — enforce `data-model.md EasterEggState.count, EasterEggState.lastQuip, SomersaultEgg.behavior, SomersaultEgg.persistence, SomersaultEgg.edgeCases` (depends on T012, T024; path: `app.js`)
- [X] T026 [US4] Style footer and Somersault Cloud egg in `style.css`: centered footer layout, pixel cloud link with visible hover/focus states and ≥44×44 target, reserved `min-height: 1.5em` on `#cloud-quip`, `font-variant-numeric: tabular-nums` for counter, no infinite animations, reduced-motion-safe feedback — enforce `data-model.md SomersaultEgg.trigger, SomersaultEgg.counter, SomersaultEgg.liveRegion` (depends on T021, T024; path: `style.css`)
- [X] T027 [US4] Validate US4 per `quickstart.md` §4.3 E1–E8: mouse/touch/keyboard triggers, quip sequence for counts 1–6/10/72, already-at-top and rapid-click stability, reload reset with zero Cookie/Storage/network writes (DevTools), reduced-motion instant jump, JS-disabled native anchor behavior, console errors 0, and 5-person discoverability test ≥3/5 within 2 minutes; record results in `.specify/specs/001-gorilla-programmer-site/implementation-notes.md` (depends on T025, T026; paths: `index.html`, `app.js`, `style.css`, `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`)

**Checkpoint**: All four user stories functional and independently validated.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Automate static verification, update documentation, run full acceptance, remove drift, and finalize GATE-6 evidence.

- [X] T028 [P] Create `scripts/verify-site.py` (Python 3 stdlib only; UTF-8 output safe on Windows) implementing `quickstart.md` V1–V9 checks: UTF-8 decode of site files; required IDs/unique IDs/single `h1`/heading hierarchy/landmarks/skip link; nav ≤6 & every internal anchor resolves; zero external `<a href>`/external resources/forms/email/`mailto:`/`tel:` (allow only self canonical/og:url & SVG `xmlns`); `lang="en"` and zero CJK chars in rendered text/meta; zero color emoji code points; grayscale-only colors in `style.css`/inline SVG attrs (R=G=B) (static part of SC-004; rendered grayscale is manually verified in T022/T030 per quickstart §4.8); core four files ≤ 307,200 bytes / 300 KiB (`Site.resourceBudget` in `data-model.md`); content hook counts/ranges & `N / 5 bananas` text (data-model.md §2.4–2.8); explicit forbidden-term checks all = 0 for `Trae Solo`, old anchor IDs as `id` attributes (`id="intro"`, `id="setup"`, `id="basic"`, `id="advanced"`, `id="agent"`, `id="mcp"`, `id="examples"`), `King Kong`, `Donkey Kong`, `Black Myth`, `Lorem ipsum`, `[TBD]`, `TODO` across site files `index.html`/`style.css`/`app.js`/`favicon.svg`; full `ShareMetadata` fields presence (data-model.md §2.8); cloud egg initial state (`#cloud-egg[href="#home"]`, `#cloud-count`="0", `#cloud-quip` empty with role/aria-live); exit 0 on pass, 1 on failure with clear PASS/FAIL lines (path: `scripts/verify-site.py`)
- [X] T029 [P] Update `README.md` for the new site: fictional character description (Blue Monkey / Programmer Wukong), local preview `python -m http.server 8000`, static verification `python scripts/verify-site.py`, repository file map, GitHub Pages deployment notes (owner makes repo public / enables Pages `main` root, `.nojekyll`), and links to SDD artifacts under `.specify/specs/001-gorilla-programmer-site/`; do not alter site UI copy or re-introduce old tutorial text as current instructions (path: `README.md`)
- [X] T030 Run full `quickstart.md` validation end-to-end and record SC-001 ~ SC-012 evidence in `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`: `python scripts/verify-site.py` all PASS; serve `python -m http.server 8000`; complete §4.1–§4.8 (incl. SC-004 rendered grayscale spot-check & pixel-art baseline, Lighthouse mobile/desktop four scores ≥90, zero critical/serious a11y violations, five viewports, 200% zoom, JS-disabled, console errors 0, resource budget ≤ 307,200 bytes / 300 KiB); SC-012 timed maintainer test (edit/add one project card and preview in ≤10 min); confirm SC-011 status/blocked reason (depends on T023, T027, T028, T029; paths: `index.html`, `style.css`, `app.js`, `scripts/verify-site.py`, `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`)
- [X] T031 Perform final content/consistency cleanup: diff rendered text of `index.html` against `content-spec.md` word-for-word (zero drift, zero placeholder/old tutorial/forbidden IP terms), verify all user-visible text English, remove unused CSS rules/SVG symbols, run `python -m py_compile scripts/verify-site.py` and (if Node available) `node --check app.js`, re-run `python scripts/verify-site.py`; if any fix changes behavior/spec meaning, update corresponding SDD artifact first and note it (depends on T030; paths: `index.html`, `style.css`, `app.js`, `scripts/verify-site.py`, `content-spec.md`)
- [X] T032 Finalize GATE-6 evidence and gate log: append deployment probe results (or blocked note) and acceptance summary to `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`; update `.specify/assess/README.md` gate table (GATE-4 ~ GATE-6 statuses) and mark GATE-6 as ⏳ pending human confirmation; ensure no unintended files modified; STOP and report to owner without deploying/committing unless owner explicitly instructs (depends on T031; paths: `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`, `.specify/assess/README.md`)

---

## Phase 8: Change Request CR-001 — MDPro Fun Recommendation (owner, 2026-12-26)

**Goal**: 在 Manifesto 板块内用有趣的英文文案向读者推荐 MDPro（`https://github.com/bluewukong/MDPro`），并允许全站唯一的 1 条外链（新标签页 + 安全 rel + 新标签提示）；不新增 section/导航项，其余零外链与零外域运行时请求策略不变；宪法同步升至 v1.1.0（MINOR 窄例外）。

**Independent Test**: 在本地预览滚动到 Manifesto 底部，看到英文趣味推荐块（标题/正文/按钮式链接）；点击链接在新标签页打开 MDPro GitHub；DevTools Network 点击前无任何外域请求；`python scripts/verify-site.py` 验证唯一外链 URL/target/rel/可访问名与其余锚点；`[data-mdpro-promo]` 数量 1 且在 `#manifesto` 内（SC-013）。

- [X] T033 [CR-001] Update SDD artifacts for CR-001: add spec FR-023 + SC-013 + US2 scenario 8 + Edge Cases/Assumptions/MDPro Promo entity, amend constitution v1.0.0→v1.1.0 (narrow single-link exception), update plan/research D-11/quickstart V2 & §4.2/§6; enforce `data-model.md MdproPromo.eyebrow, MdproPromo.heading, MdproPromo.body, MdproPromo.linkLabel, MdproPromo.linkHint, MdproPromo.linkAccessibleName, MdproPromo.linkHref, MdproPromo.linkTarget, MdproPromo.linkRel` (paths: `.specify/memory/constitution.md`, `.specify/specs/001-gorilla-programmer-site/spec.md`, `plan.md`, `research.md`, `data-model.md`, `contracts/ui-contract.md`, `content-spec.md`, `quickstart.md`)
- [X] T034 [CR-001] Add MDPro promo block markup in `index.html` inside `#manifesto` after `ol.law-list`: `<aside class="mdpro-promo" data-mdpro-promo aria-labelledby="mdpro-title">` with eyebrow `// FIELD-TESTED TOOL`, `<h3 id="mdpro-title">Even a Gorilla Has to Read the Docs</h3>`, body copy, and sole external link `<a class="btn btn--primary mdpro-promo__link" href="https://github.com/bluewukong/MDPro" target="_blank" rel="noopener noreferrer">Inspect MDPro on GitHub <span class="mdpro-promo__hint">(opens in a new tab)</span></a>` — copy exactly from `content-spec.md` §7.2; enforce `data-model.md MdproPromo.eyebrow, MdproPromo.heading, MdproPromo.body, MdproPromo.linkLabel, MdproPromo.linkHint, MdproPromo.linkAccessibleName, MdproPromo.linkHref, MdproPromo.linkTarget, MdproPromo.linkRel` (depends on T033; path: `index.html`)
- [X] T035 [CR-001] Add `.mdpro-promo` styles in `style.css`: pixel-bordered callout card (`border: 2px solid var(--border-strong)`, hard offset shadow, `background: var(--surface)`, spacing after law list), heading/body typography, `.mdpro-promo__link` that wraps gracefully on narrow screens (flex-wrap, text-align left, ≥44×44 target), visible hover/focus states, `.mdpro-promo__hint` readable; grayscale tokens only, no blur shadows/gradients/rounded corners; reduced-motion/forced-colors compatible; enforce `data-model.md MdproPromo.linkLabel, MdproPromo.linkHint, MdproPromo.linkRel` (depends on T034; path: `style.css`)
- [X] T036 [CR-001] Update `scripts/verify-site.py` and `README.md` for CR-001: allow exactly one external `<a>` (`https://github.com/bluewukong/MDPro`, `target="_blank"`, `rel` contains `noopener` + `noreferrer`, inside `[data-mdpro-promo]` within `#manifesto`, accessible text includes `Inspect MDPro on GitHub` + `(opens in a new tab)`), all other `<a>` remain internal anchors; URL occurrences in `index.html` become exactly 3 (canonical, og:url, MDPro); keep zero external runtime resource requests; add V5 MdproPromo hook/copy checks; update README statements from "no external links" to the single approved MDPro exception with link; enforce `data-model.md MdproPromo.linkHref, MdproPromo.linkTarget, MdproPromo.linkRel, MdproPromo.linkAccessibleName, MdproPromo.DOM hook, Site.resourceBudget` (depends on T034, T035; paths: `scripts/verify-site.py`, `README.md`)
- [X] T037 [CR-001] Re-run validation and record CR-001 evidence in `.specify/specs/001-gorilla-programmer-site/implementation-notes.md` + `analysis.md` Round 4: `python scripts/verify-site.py` all PASS (including updated V1/V2/V5), `py_compile`, `node --check app.js`, Node behavior tests, real Chrome CDP browser check (MDPro promo visible, link attrs/target/rel/accessible text, no external network before click, 5 viewports still no horizontal scroll, console errors 0), content-spec §7.2 copy check; update `.specify/assess/README.md` GATE-6 note; do not commit/deploy (depends on T036; paths: `.specify/specs/001-gorilla-programmer-site/implementation-notes.md`, `.specify/specs/001-gorilla-programmer-site/analysis.md`, `.specify/assess/README.md`)

---

## Phase 9: Change Request CR-002 — Gorilla Avatar Redesign (owner, 2026-12-26)

**Goal**: 重绘头像/favicon，使像素形象更像大猩猩（厚重眉脊、深色面罩、宽鼻翼、突出浅灰口鼻/宽嘴、灰色毛色）；保持严格灰度、16×16 整数网格 `crispEdges` 像素风，不引入位图/彩色/外部资源。

- [X] T038 [CR-002] Redesign `#px-gorilla` inline symbol in `index.html` and `favicon.svg` into a multi-tone grayscale pixel gorilla head (fur `#8a8a8a`, heavy white brow ridge `#f7f7f7`, dark face `#2e2e2e`, wide light muzzle `#c7c7c7`, nostrils/mouth/eyes `#0a0a0a`, symmetric eye glints `#ffffff`, 16×16 crispEdges `<rect>` grid); update `contracts/ui-contract.md` icon/favicon color rows + `research.md` D-02/`D-03` grayscale token palette; extend `scripts/verify-site.py` V4 favicon palette check to approved grayscale palette; re-run static (`92/92`) and real-browser validation; record CR-002 in `analysis.md` Round 5 & `implementation-notes.md`; publish via git commit/push; enforce `data-model.md CharacterPersona.visualAltLabel, Site.resourceBudget` (paths: `index.html`, `favicon.svg`, `style.css`, `scripts/verify-site.py`, `.specify/specs/001-gorilla-programmer-site/{research,contracts,analysis,implementation-notes}.md`)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — T001 and T002 are `[P]` and can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion — **BLOCKS all user stories**.
  - T003 `[P]` and T004 `[P]` run in parallel (different files).
  - T005 depends on T004 (same `index.html`).
  - T006 depends on T003 + T004 (same `style.css` + markup contract).
- **User Story 1 (Phase 3)**: Can start after Foundational. T007 → T008 (same file `index.html`); T009 depends on T007+T003; T010 depends on T008+T003; T011 depends on T009+T010.
- **User Story 2 (Phase 4)**: Can start after Foundational; content insertion in `index.html` follows T008 (file ordering only, no content dependency). T012 `[P]` (edits `app.js` only); T013 → T014 → T015 (same `index.html`); T016 depends on T009, T010, T013–T015 (same `style.css`); T017 depends on T012+T016.
- **User Story 3 (Phase 5)**: T018 `[P]` independent (`favicon.svg`); T019 depends on T004 (`index.html`); T020 depends on T019; T021 depends on T016 (`style.css`); T022 depends on T018+T020+T021; T023 depends on T022 + owner GitHub Pages platform settings.
- **User Story 4 (Phase 6)**: T024 depends on T020 (`index.html`); T025 depends on T012 + T024 (`app.js`); T026 depends on T021 + T024 (`style.css`); T027 depends on T025+T026.
- **Polish (Phase 7)**: T028 `[P]` and T029 `[P]` run in parallel after site code stabilizes (T024–T026 complete); T030 depends on T023, T027, T028, T029; T031 depends on T030; T032 depends on T031.
- **Sequential rule**: When running without parallel staffing, complete phases in order T001 → T032. Within a phase, respect the task dependencies listed above; never edit the same file concurrently.

### User Story Dependencies

- **US1 (P1)**: Depends only on Foundational; no dependency on US2/US3/US4 — delivers standalone MVP (Hero + About).
- **US2 (P1)**: Depends only on Foundational (plus file ordering after US1's About markup); independently testable with its own nav/menu/content acceptance.
- **US3 (P2)**: Depends only on Foundational and existing markup/CSS for audit; metadata/favicon can start immediately after T004/T016; SC-011 requires owner platform action.
- **US4 (P3)**: Depends only on Foundational + footer insertion point (`</main>`); only light integration with existing nav/menu JS (`app.js` shared file, sequential after T012).

### Within Each User Story

- Markup (`index.html`) before styling (`style.css`) before story verification.
- JS (`app.js`) contract implemented before interaction validation.
- Each story ends with an independent validation task recorded in `implementation-notes.md` before moving to the next priority.
- No implementation task may contradict `content-spec.md` / `data-model.md`; if a conflict is found, fix `spec.md` / plan artifacts first (quality gate discipline).

### Parallel Opportunities

- **Setup**: T001 `[P]` + T002 `[P]`.
- **Foundational**: T003 `[P]` (`style.css`) + T004 `[P]` (`index.html`).
- **US2**: T012 `[P]` (`app.js`) can run while T013–T015 (`index.html`) are being edited by another worker after T008.
- **US3**: T018 `[P]` (`favicon.svg`) independent of everything else; can be done anytime after T001.
- **Polish**: T028 `[P]` (`scripts/verify-site.py`) + T029 `[P]` (`README.md`) after site code stabilizes.

---

## Parallel Example: User Story 1

```bash
# After Foundational completes, edit different files concurrently:
Task: "T007 [US1] Build Hero section markup in index.html"
Task: "T003/T004 foundation already complete; T009 Hero CSS must wait for T007 then edits style.css"

# Within US1, CSS tasks touch the same style.css sequentially:
# T009 Hero CSS -> T010 About CSS -> T011 US1 validation
```

## Parallel Example: User Story 2

```bash
# After T008 (About markup) and Foundational are complete:
Task: "T012 [P] [US2] Implement mobile menu JS in app.js"
Task: "T013 [US2] Build Skills markup in index.html (then T014, T015 sequentially)"
# After T016 style.css done: T017 US2 validation
```

## Parallel Example: US3 / Polish

```bash
# US3:
Task: "T018 [P] [US3] Create favicon.svg"
Task: "T019 [US3] Complete head metadata in index.html"

# Polish:
Task: "T028 [P] Create scripts/verify-site.py"
Task: "T029 [P] Update README.md"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001–T002)
2. Complete Phase 2: Foundational (T003–T006) — CRITICAL, blocks all stories
3. Complete Phase 3: User Story 1 (T007–T011)
4. **STOP and VALIDATE**: Run `quickstart.md` §4.1 + Hero/About checks; confirm SC-001; record evidence
5. Demo/review MVP before continuing

### Incremental Delivery (full P1 MVP → P2 → P3)

1. Setup + Foundational → foundation ready
2. US1 → validate independently → Hero/About MVP
3. US2 → validate independently → full P1 single-page intro (nav + content + no-JS)
4. US3 → validate locally + attempt SC-011 deployment probe → shareable & accessible
5. US4 → validate E1–E8 → complete feature with Somersault Cloud easter egg
6. Polish (T028–T032) → automated static verification, README, full quickstart validation, cleanup, GATE-6 evidence
7. Each increment adds value without breaking previous stories

### Parallel Team Strategy

1. One worker completes Setup + Foundational (T003/T004 in parallel if two workers)
2. After Foundational:
   - Worker A: US1 markup/CSS (T007–T011)
   - Worker B (after T008 exists): T012 app.js menu; T018 favicon.svg can be done independently anytime
3. After US1 markup/CSS: Worker A US2 sections/CSS while Worker B works on favicon/metadata prep if ready
4. After site code stabilizes: T028 verify script + T029 README in parallel
5. T030–T032 sequential validation, cleanup, gate evidence

---

## Notes

- `[P]` tasks = different files, no dependencies on incomplete tasks; same-file edits (especially `index.html` and `style.css`) are never marked `[P]`.
- `[Story]` labels map tasks to spec user stories (US1–US4) for traceability; Setup/Foundational/Polish have no story label.
- Verification is via `scripts/verify-site.py` (static assertions) + `quickstart.md` (browser/manual/DevTools); no unit test framework is added (zero-build constraint).
- Do not introduce colored values, external links/resources, forms, cookies/storage, frameworks, build tooling, or placeholder copy while implementing any task.
- Any ambiguity/conflict discovered during implementation MUST be routed back to `spec.md` / plan artifacts and re-validated before proceeding (constitution V / quality-gate rule).
- Commit remains an owner decision unless the owner explicitly instructs otherwise; each task or logical group can be committed independently.
- GATE-4 (tasks confirmation) is pending human approval before `speckit.analyze`; GATE-5 (`analyze`) must pass before `speckit.implement`.
- **CR-001 (Phase 8, T033–T037)**: owner change request 2026-12-26 adding the fun MDPro recommendation block and the single allowed external link in Manifesto; constitution amended v1.0.0 → v1.1.0 (MINOR narrow exception); all earlier zero-external-link rules remain in force everywhere else. All 37 tasks are marked `[X]`; GATE-6 human acceptance was confirmed by the owner on 2026-12-26 (see `implementation-notes.md` §5/§7; SC-011 online deployment remains blocked pending owner GitHub settings).
- **CR-002 (Phase 9, T038)**: owner request 2026-12-26 to regenerate the gorilla avatar because the original looked insufficiently gorilla-like; redesigned `#px-gorilla` + `favicon.svg` to multi-tone grayscale pixel gorilla (all 38 tasks marked `[X]`); static verify 92/92, Chrome CDP 28/28, then committed/pushed to publish online.
