# Phase 1 Data Model — 001-gorilla-programmer-site

**Date**: 2026-12-26
**Input**: `spec.md`（Key Entities / FR）、`research.md`、`constitution.md`
**说明**：本站为纯静态展示页，**无数据库、无后端、无用户数据、无持久化状态**。下表的“实体”指**内容数据模型与 DOM 契约**（供 `content-spec.md`、`index.html` 与验证脚本共同遵循），不是运行时数据库表。

## 1. 实体总览与关系

```text
Site (root page index.html)
├── ShareMetadata (1)        — head 元数据（标题/描述/OG/Twitter/canonical/favicon）
├── CharacterPersona (1)     — 角色设定（Blue Monkey / Programmer Wukong）
├── Section (7)              — 6 核心 section + footer
│   ├── Hero (#home)         — 含视觉标识、Slogan、2 CTA、4 条 quick facts
│   ├── About (#about)       — 3 段 + 3 个 PersonaTag
│   ├── Skills (#skills)
│   │   └── SkillCategory (3..N, 规划 3)
│   │       └── SkillItem (total >= 8, 规划 12；含 bananaTier 1..5)
│   ├── Works (#works)
│   │   └── ProjectCard (3..6, 规划 4；无链接，仅 statusLabel)
│   ├── Manifesto (#manifesto)
│   │   ├── ManifestoLaw (3..5, 规划 5；有序编号)
│   │   └── MdproPromo (1；CR-001 推荐块；全站唯一外链)
│   ├── Habitat (#habitat)
│   │   └── HabitatEntry (规划 4；纯文本，无 URL/邮箱/表单)
│   └── Footer (#footer)
│       ├── EasterEggTrigger (1：Somersault Cloud <a href="#home">)
│       ├── EasterEggCounter (1：Somersaults: N)
│       └── EasterEggQuip (1：aria-live 状态区)
└── EasterEggState (ephemeral, JS memory only)
```

无跨实体引用数据库；唯一强关系：`SkillCategory 1—N SkillItem`、`Site 1—1 ShareMetadata/CharacterPersona`、`Footer 1—1 SomersaultEgg`。

## 2. 实体定义

### 2.1 Site / Page

| 字段 | 类型 | 约束 | 对应需求 |
|------|------|------|----------|
| `htmlLang` | string | 必须为 `en`；不得出现其他语言声明 | FR-011 |
| `title` | string | 唯一、英文、含 "Blue Monkey" 与 "Programmer Wukong"；无旧教程字样 | FR-011、FR-016、SC-011 |
| `metaDescription` | string | 英文、≤160 字符、含角色名与虚构声明 | FR-011、FR-016 |
| `structure` | ordered list | 顺序固定：Hero → About → Skills → Works → Manifesto → Habitat → Footer；6 个核心 `<section>` + 1 个 `<footer>` | FR-003、D3-A |
| `landmarks` | semantics | 一个 `<header>`、一个 `<main id="main-content">`、一个 `<footer>`、内含 `<nav aria-label="Primary">`；唯一 `<h1>`；skip link `href="#main-content"` | FR-010、FR-014 |
| `navItems` | ordered list | 6 个锚点：Home `#home`、About `#about`、Skills `#skills`、Works `#works`、Manifesto `#manifesto`、Habitat `#habitat`；数量 ≤6 | FR-010 |
| `resourceBudget` | bytes | 核心资源（index.html + style.css + app.js + favicon.svg）未压缩总和 ≤ 307,200 bytes（300 KiB） | FR-018、SC-008 |

### 2.2 CharacterPersona（角色设定）

| 字段 | 值 / 约束 | 来源 |
|------|-----------|------|
| `primaryTitle` | `Blue Monkey`（规范术语，不得改写为其他主称号） | Clarify Q1 / FR-002 |
| `alias` | `Programmer Wukong`（副标题/别名） | Clarify Q1 / FR-002 |
| `species` | `blue gorilla`（写作 `gorilla`；`Monkey` 仅作为自嘲昵称出现） | Clarify Q1 / FR-002 |
| `fictional` | `true`（必须出现 “fictional” 声明，不得含真实个人信息） | D1-B / FR-002、FR-009 |
| `slogan` | 见 `content-spec.md` §3（英文，唯一） | FR-004 / Q5 |
| `personaTags` | 恰好 3 项，英文全大写短标签，每项 `data-persona-tag` | FR-005 |
| `visualAltLabel` | 英文替代文本，如 `Pixel-art portrait of Blue Monkey, a fictional blue gorilla programmer` | FR-014 |
| `ipGuardrails` | 禁止 King Kong / Donkey Kong 等已注册角色名与《黑神话：悟空》等现代作品造型；Wukong 仅取公有领域古典典故 | FR-002 |

### 2.3 Section（板块）

| 字段 | 类型 | 约束 |
|------|------|------|
| `key` | enum | `home` `about` `skills` `works` `manifesto` `habitat` `footer` |
| `id` | DOM id | 与 `key` 一致（`#home` 等）；页面内唯一；所有导航锚点可解析 |
| `heading` | heading element | Hero 用唯一 `<h1>`（`Blue Monkey`）；About/Skills/Works/Manifesto/Habitat 各用 1 个 `<h2>`（共 5 个）；层级不得跳级（h1→h2→h3） |
| `label` | eyebrow | 英文编号小标签（如 `01 // ABOUT`），`aria-hidden="true"` 或装饰性文本（不参与标题层级） |
| `order` | integer | 1..6 核心板块顺序固定；Footer 为第 7 区且不占导航项 |

### 2.4 SkillCategory 与 SkillItem

| 字段 | 类型 | 约束 |
|------|------|------|
| `category.name` | string | 英文；≥3 个分类（规划 3 类） |
| `category.items` | list | 合计 ≥8 项（规划 12 项）；每类非空 |
| `item.name` | string | 英文技能名，无重复 |
| `item.bananaTier` | integer | 1..5（含 1 与 5）；以“填充数量 + 文本 `N / 5 bananas`”双通道表达，不得仅靠颜色；填充图标 aria-hidden，文本可读 |
| `item.ratingText` | string | 例如 `4 / 5 bananas`（与 bananaTier 一致） |
| `DOM hooks` | attributes | 分类容器 `data-skill-category`；单项 `data-skill-item`；每项含 `data-banana-tier="N"` |

**校验规则**：`len(categories) >= 3`；`sum(items) >= 8`；每项 `1 <= tier <= 5`；页面渲染文本包含该数值文本；图标不携带可访问名称（由文本承担）。

### 2.5 ProjectCard（虚构项目卡）

| 字段 | 类型 | 约束 |
|------|------|------|
| `name` | string | 英文项目名，3–6 张卡（规划 4），不重复 |
| `blurb` | string | 1–2 句英文虚构简介 |
| `tags` | list[string] | 2–4 个标签，英文 |
| `statusLabel` | string | 非链接状态 `Fictional — coming soon`；必须是纯文本元素（不得为 `<a>`/`<button>`），不得带 `href`/`onclick` |
| `DOM hook` | attribute | 卡片容器 `data-project-card` |

**校验规则**：`3 <= cards <= 6`；每卡 `2 <= len(tags) <= 4`；卡片子树内不得出现 `href` 或外部 URL；无死链。

### 2.6 ManifestoLaw（信条条目）

| 字段 | 类型 | 约束 |
|------|------|------|
| `index` | integer | 1..N 连续编号（`<ol>` 自然或显式编号），N ∈ [3, 5]，规划 5 条 |
| `text` | string | 一句英文幽默信条，非冒犯/无歧视/非 NSFW；不得与他条重复 |
| `DOM hook` | attribute | 每条 `<li>` 带 `data-law` |

### 2.7 HabitatEntry（栖息地条目，纯文本）

| 字段 | 类型 | 约束 |
|------|------|------|
| `label` | string | 英文短标签（如 `Canopy HQ`、`Handle`） |
| `value` | string | 英文虚构内容；不含任何真实 URL、邮箱、电话、可点击外链；规划 4 条 |
| `DOM hook` | attribute | 每条容器带 `data-habitat-entry` |

**校验规则**：`habitat` 板块子树内 `a[href]` 数量为 0；不出现 `http://`、`https://`、`mailto:`、`tel:`、表单元素（`<form>`/`<input>`/`<textarea>`/`<select>`）；全局 `<a href>` 外链仅允许 `MdproPromo.linkHref` 一条（见 §2.11），其余均为站内 `#` 锚点。

### 2.8 ShareMetadata（分享元数据）

| 字段 | 约束 |
|------|------|
| `canonical` | `https://bluewukong.github.io/`（自引用，唯一允许的站点外显 URL，位于 `<link rel="canonical">`，非 `<a>`） |
| `og:type` | `website` |
| `og:url` | `https://bluewukong.github.io/` |
| `og:site_name` | `Blue Monkey — Programmer Wukong` |
| `og:title` / `twitter:title` | 与 `<title>` 一致 |
| `og:description` / `twitter:description` | 与 `meta description` 一致 |
| `twitter:card` | `summary` |
| `theme-color` | `#0a0a0a`（纯灰度） |
| `favicon` | `favicon.svg`（`type="image/svg+xml"`，仅黑白灰） |
| `og:image` | 不设置（见 research D-07） |

**校验规则**：≤160 字符描述；所有 meta 文本为英文；不出现旧教程标题/关键词；除 canonical/og:url 外不得出现其他 `https?://`（`xmlns` 命名空间除外）。

### 2.9 SomersaultEgg（筋斗云彩蛋）

| 字段 | 类型 | 约束 |
|------|------|------|
| `trigger` | element | 唯一 `<a id="cloud-egg" href="#home" aria-label="Ride the Somersault Cloud back to top (easter egg)">`；可见文本 `Somersault Cloud ↑`（含 `#px-cloud` 装饰图标 `aria-hidden="true"`）；可聚焦、≥44×44 逻辑像素 |
| `counter` | element | `#cloud-count` 初始文本 `0`，外层可见文本 `Somersaults: 0`；非链接文本 |
| `liveRegion` | element | `#cloud-quip`，`role="status"` `aria-live="polite"`；初始为空；CSS 预留 min-height 防布局跳动；触发后台词保留至下一次触发或刷新重置（无自动隐藏超时） |
| `quipSelection` | function | 纯函数 `pickQuip(count)`：`count % 72 === 0` → 72 台词；否则 `count % 10 === 0` → 10 台词；否则 `count % 5 === 0` → 5 台词；否则 `count === 1` → 首跳台词；否则按 `(count - 2) % 4` 取轮换台词（精确文案见 `content-spec.md` §9.1） |
| `behavior` | interaction | 有 JS：拦截点击 → count+1 → 更新 counter 文本 → 更新 liveRegion 台词 → 回顶部（`prefers-reduced-motion` 时即时，否则平滑）；无 JS：`href="#home"` 原生回顶，counter 保持 `0`，无 JS 错误 |
| `persistence` | none | 仅内存变量；不使用 Cookie/localStorage/sessionStorage/Cache API；无网络请求；刷新重置为 0 |
| `edgeCases` | behavior | 已在顶部触发仍计数+台词且页面稳定；快速连点不抛错、不溢出；减弱动态效果可用；高对比度模式可辨识 |

### 2.10 EasterEggState（瞬时状态）

| 字段 | 类型 | 生命周期 | 约束 |
|------|------|----------|------|
| `count` | integer ≥ 0 | 页面加载初始化为 0；刷新/重载重置 | 仅内存；每次触发 +1；不持久化、不上报 |
| `lastQuip` | string | 每次触发更新 | 写入 `#cloud-quip` 供 `aria-live` 播报；不持久化 |

### 2.11 MdproPromo（MDPro 推荐块，CR-001 2026-12-26）

> 位置：`#manifesto` 板块内、`<ol class="law-list">` 之后；容器 `<aside class="mdpro-promo" data-mdpro-promo aria-labelledby="mdpro-title">`；不新增 `<section>`、不新增导航项；文案基准见 `content-spec.md` §7.2。

| 字段 | 类型 | 约束 | 对应需求 |
|------|------|------|----------|
| `eyebrow` | string | `// FIELD-TESTED TOOL`；装饰 `aria-hidden="true"` | FR-023 |
| `heading` | string | `Even a Gorilla Has to Read the Docs`；`<h3 id="mdpro-title">`（h2→h3 层级合法） | FR-023、FR-014 |
| `body` | string | `When Blue Monkey is buried in Markdown, he opens MDPro — a read-only Markdown reader built for the AI coding era. Double-click a .md file, read it cleanly, close it. No editing, no library, no fuss. Think of it as a banana for your documentation.`；准确描述 MDPro，不虚构功能 | FR-023、FR-021 |
| `linkLabel` | string | `Inspect MDPro on GitHub`（可见文本，≥44×44 目标，按钮样式复用 `.btn.btn--primary`） | FR-023、FR-013 |
| `linkHint` | string | `(opens in a new tab)`（可见文本，紧随 label） | FR-023、FR-014 |
| `linkAccessibleName` | string | `Inspect MDPro on GitHub (opens in a new tab)`（label + hint 自然形成的可访问名称） | FR-023、FR-014 |
| `linkHref` | URL | 精确 `https://github.com/bluewukong/MDPro`；全站唯一外部 `<a href>` | FR-023、SC-002、SC-013 |
| `linkTarget` | attribute | `_blank` | FR-023、SC-013 |
| `linkRel` | attribute | `noopener noreferrer` | FR-023、SC-013 |
| `DOM hook` | attribute | 容器 `data-mdpro-promo`；数量恰好 1 且位于 `#manifesto` 子树内 | FR-023、verify-site.py |

**校验规则**：`[data-mdpro-promo]` 数量 = 1 且在 `#manifesto` 内；链接 `href` 精确匹配 `linkHref`、`target="_blank"`、`rel` 含 `noopener`+`noreferrer`；可访问名称/可见文本包含 `linkLabel` 与 `linkHint`；全站其他 `<a>` 不得有外部 href；Works/Habitat 子树 `a[href]` 数量 = 0；该链接点击前站点零外域请求（不加载 MDPro 资源）。

## 3. 验证映射（可测试性）

| 数据模型约束 | 自动化验证（`scripts/verify-site.py`） | 手工验证（`quickstart.md`） |
|--------------|----------------------------------------|------------------------------|
| Site 结构/ID/标题层级/skip link | HTML 解析计数与断言 | 屏幕阅读器地标巡检 |
| 外链唯一例外（1 条 MDPro）、其余外链为 0、无表单/邮箱 | 解析全部 `a[href]`、`[data-mdpro-promo]` 断言、`form/input`、文本正则 | 目视检查 Manifesto 推荐块 / Works / Habitat |
| 英文-only、无中文、无彩色 Emoji | 抽取渲染文本/meta 断言 CJK/Emoji 为 0 | SC-003 抽查截图 |
| 灰度约束 | 解析 style.css 与内联 SVG/attrs 颜色值断言 R=G=B | SC-004 截图/取色 |
| 资源预算 ≤307,200 bytes（300 KiB） | 累加四文件字节数 | DevTools Network 体积复核 |
| Skills/Works/Manifesto/Tags/Habitat 数量 | `data-*` 钩子计数与范围断言 | US2 验收场景核对 |
| 旧教程残留为 0 | 禁用词/旧 ID 断言 | SC-011 线上/本地标题核对 |
| MDPro 推荐块（`MdproPromo.*`） | `[data-mdpro-promo]` 计数/位置/文案关键句/唯一外链属性断言（V2/V5 扩展） | §4.2 推荐块可见、链接新标签打开、点击前 0 外域请求 |
| 筋斗云契约（href、aria、初始状态） | DOM 断言 `#cloud-egg` 属性与 `#cloud-count` 初始 0 | 交互/键盘/无 JS/reduced-motion |
| 对比度 AA、≥44px 目标、五档视口、Lighthouse ≥90 | 设计令牌静态对比度计算（可选校验） | 手工 + DevTools 审计 |
