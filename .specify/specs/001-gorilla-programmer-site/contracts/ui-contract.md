# UI Contract — 001-gorilla-programmer-site

**Date**: 2026-12-26
**Applies to**: `index.html`, `style.css`, `app.js`, `favicon.svg`, `scripts/verify-site.py`
**Sources of truth**: `spec.md`（FR-001 ~ FR-022、SC-001 ~ SC-012）、`content-spec.md`（英文文案）、`data-model.md`（字段与 DOM hooks）

本文件定义站点对用户、辅助技术、验证脚本与部署环境暴露的接口契约。任何实现偏离须先回写本契约与相关 SDD 制品。

---

## 1. 文档与资源契约

| 资源 | 路径 | 约束 |
|------|------|------|
| 页面 | `index.html`（仓库根） | UTF-8，唯一入口；无旧教程残留 |
| 样式 | `style.css`（仓库根，相对引用 `./style.css`） | 单文件；`:root` 设计令牌；仅灰度色值 |
| 脚本 | `app.js`（仓库根，`<script src="app.js" defer></script>`） | 原生 JS，无依赖；渐进增强；无网络/存储 API |
| 图标 | `favicon.svg`（仓库根） | 多灰阶像素大猩猩头，仅使用灰阶令牌（`#0a0a0a`/`#2e2e2e`/`#8a8a8a`/`#c7c7c7`/`#f7f7f7`/`#ffffff`，R=G=B）；`<link rel="icon" href="favicon.svg" type="image/svg+xml">` |
| Jekyll 跳过 | `.nojekyll`（仓库根） | 空文件 |
| 验证脚本 | `scripts/verify-site.py` | Python 3 标准库；无第三方依赖；退出码 0/1 |
| 文档 | `README.md`（仓库根） | 更新为新站点说明、本地预览与发布说明 |

**禁止**：外部 `src`/`href` 资源（字体、CSS、JS、图片、图标库）；除下方唯一 MDPro 例外外，任何 `<a href>` 指向 `http://`、`https://`、`mailto:`、`tel:` 或协议相对 `//`；脚本内 `fetch`/`XMLHttpRequest`/`WebSocket`/`sendBeacon`；`document.cookie`/`localStorage`/`sessionStorage`/`indexedDB`；`<form>`/`<input>`/`<textarea>`/`<select>`。

**唯一允许的站外 URL 文本与外部链接（CR-001）**：
- `<a href="https://github.com/bluewukong/MDPro" target="_blank" rel="noopener noreferrer">`：全站唯一外部 `<a>`，必须位于 `#manifesto` 的 `[data-mdpro-promo]` 内（见 §2.4）；不得引入 MDPro 的任何外部运行时资源（CSS/JS/图片/字体）。
- `<link rel="canonical" href="https://bluewukong.github.io/">` 与 `<meta property="og:url" content="https://bluewukong.github.io/">`（自引用元数据，非 `<a>`、非资源请求）。
- SVG 的 `xmlns="http://www.w3.org/2000/svg"` 命名空间字符串不计为外链（验证脚本显式豁免）。

## 2. DOM 结构与 ID 契约

```html
<!DOCTYPE html>
<html lang="en">
<head>
  ...title, description, canonical, OG/Twitter, theme-color, favicon, style.css...
</head>
<body>
  <a class="skip-link" href="#main-content">Skip to main content</a>
  <header class="site-header">
    <a class="brand" href="#home" aria-label="Blue Monkey — home">…BLUE MONKEY…</a>
    <button class="nav-toggle" type="button" hidden aria-controls="primary-nav" aria-expanded="false" aria-label="Toggle navigation menu">Menu</button>
    <nav id="primary-nav" class="site-nav" aria-label="Primary">
      <ul class="nav-list">
        <li><a href="#home">Home</a></li>
        <li><a href="#about">About</a></li>
        <li><a href="#skills">Skills</a></li>
        <li><a href="#works">Works</a></li>
        <li><a href="#manifesto">Manifesto</a></li>
        <li><a href="#habitat">Habitat</a></li>
      </ul>
    </nav>
  </header>
  <main id="main-content" tabindex="-1">
    <section id="home" aria-labelledby="home-title">…唯一 h1#home-title…</section>
    <section id="about" aria-labelledby="about-title">…</section>
    <section id="skills" aria-labelledby="skills-title">…</section>
    <section id="works" aria-labelledby="works-title">…</section>
    <section id="manifesto" aria-labelledby="manifesto-title">
      …eyebrow, staff icon, h2#manifesto-title, intro, ol.law-list (5 × li[data-law])…
      <aside class="mdpro-promo" data-mdpro-promo aria-labelledby="mdpro-title">
        …eyebrow, h3#mdpro-title, body, a.btn.btn--primary.mdpro-promo__link (sole external link)…
      </aside>
    </section>
    <section id="habitat" aria-labelledby="habitat-title">…</section>
  </main>
  <footer id="footer">
    …copyright + cloud egg (#cloud-egg, #cloud-count, #cloud-quip)…
  </footer>
  <script src="app.js" defer></script>
</body>
</html>
```

### 2.1 必需 ID（全页唯一）

| ID | 元素 | 断言 |
|----|------|------|
| `main-content` | `<main>` | `tabindex="-1"`；skip link 目标 |
| `home` | `<section>` | 导航/品牌/筋斗云目标；含唯一 `<h1 id="home-title">` |
| `about` | `<section>` | 含 `<h2 id="about-title">` |
| `skills` | `<section>` | 含 `<h2 id="skills-title">` |
| `works` | `<section>` | 含 `<h2 id="works-title">` |
| `manifesto` | `<section>` | 含 `<h2 id="manifesto-title">` 与 `[data-mdpro-promo]` 推荐块 |
| `mdpro-title` | `<h3>` | MDPro 推荐块标题 `Even a Gorilla Has to Read the Docs`；`aside` 的 `aria-labelledby` 目标 |
| `habitat` | `<section>` | 含 `<h2 id="habitat-title">` |
| `primary-nav` | `<nav>` | `aria-label="Primary"`；按钮 `aria-controls="primary-nav"` |
| `footer` | `<footer>` | 唯一 `<footer>` |
| `cloud-egg` | `<a>` | 唯一彩蛋触发器；`href="#home"`；见 §4 |
| `cloud-count` | `<span>` | 初始文本 `0` |
| `cloud-quip` | `<p>` | `role="status"` `aria-live="polite"`；初始空文本 |

### 2.2 标题层级契约

- 全页恰好 1 个 `<h1>`（`#home-title` = `Blue Monkey`，属于 Hero 板块）。
- 其余 5 个核心板块（About / Skills / Works / Manifesto / Habitat）各 1 个 `<h2>`（共 5 个）；`Skills` 分类（3 个）、`Works` 项目名（4 个）与 Manifesto 内 MDPro 推荐块标题（1 个）使用 `<h3>`（共 8 个 h3），层级不跳级（`h1 → h2 → h3`）。
- 装饰性 eyebrow 小标签不得使用 heading 标签（用 `<p>`/`<span>` 且 `aria-hidden="true"` 或装饰性文本），不扰乱 outlined 标题结构。

### 2.4 MDPro 推荐块契约（CR-001，`#manifesto` 内）

| 元素/属性 | 契约 |
|-----------|------|
| 容器 | `<aside class="mdpro-promo" data-mdpro-promo aria-labelledby="mdpro-title">`，数量恰好 1，位于 `#manifesto` 子树、`<ol class="law-list">` 之后；不新增 `<section>`/导航项 |
| eyebrow | `<p class="section__eyebrow" aria-hidden="true">// FIELD-TESTED TOOL</p>` |
| 标题 | `<h3 id="mdpro-title">Even a Gorilla Has to Read the Docs</h3>` |
| 文案 | `content-spec.md` §7.2 `mdpro.body` 英文定稿；准确描述 MDPro（Markdown 只读阅读器、双击 `.md` 即读、无编辑/无资料库/无网络依赖），不虚构功能 |
| 链接 | `<a class="btn btn--primary mdpro-promo__link" href="https://github.com/bluewukong/MDPro" target="_blank" rel="noopener noreferrer">` 可见文本 `Inspect MDPro on GitHub (opens in a new tab)`（label + hint 两段）；全站唯一外部 `<a>` |
| 无障碍 | 焦点可见；≥44×44 逻辑像素；可访问名称含 `Inspect MDPro on GitHub (opens in a new tab)`；无 JS 时仍是可用原生链接；点击前零外域请求 |
| 禁止 | Works/Habitat/页脚等其余区域零外链；不得加载 MDPro 外部资源/脚本/图片；不得出现第二个外部 `<a>` |

### 2.3 语义地标断言

- 页面恰有：`<header>` ≥1、`<main>` =1、`<nav aria-label="Primary">` =1、`<footer>` =1。
- 所有 `<section>` 必须有可访问名称（`aria-labelledby` 指向标题或 `aria-label`）。
- 跳过链接：body 内首个可聚焦元素，`href="#main-content"`，默认视觉隐藏、聚焦时可见。

## 3. 导航与交互契约

### 3.1 导航项

- 导航锚点恰好 6 个（≤6），文本与 `content-spec.md` §1 一致；全部 `href` 以 `#` 开头并指向存在的 ID；页面内所有锚点（含 CTA、skip link、筋斗云、品牌）目标均存在。
- 品牌链接 `href="#home"` 仅作为 Home 板块锚点与品牌标识（`aria-label="Blue Monkey — home"`），不承担 “back to top” 语义；返回顶部语义唯一由页脚 `#cloud-egg` 承担（FR-010 无第二个返回顶部控件）。
- 目标板块需通过 `html { scroll-padding-top: 6rem; }`（数值按最终 sticky header 高度校准但不得为 0）保证标题不被固定顶栏遮挡。
- `scroll-behavior: smooth` 仅在 `@media (prefers-reduced-motion: no-preference)` 生效。

### 3.2 移动端菜单（渐进增强）

| 状态 | 行为 |
|------|------|
| 无 JS（`html` 无 `js` 类） | 按钮保持 `hidden`；`.nav-list` 可见（可堆叠排列），全部锚点可点击/可 Tab 聚焦 |
| 有 JS（`app.js` 执行后） | `document.documentElement.classList.add('js')`；移除按钮 `hidden`；`html.js .nav-list` 默认隐藏，点击按钮展开（加 `.is-open`）并把 `aria-expanded` 设为 `true` |
| 点击/激活按钮 | 切换展开；`aria-expanded` 同步；关闭后焦点留在按钮（若由按钮触发） |
| `Escape` | 菜单展开时关闭菜单，焦点返回按钮 |
| 点击导航链接 | 菜单关闭，允许锚点跳转 |
| 桌面宽度（≥ 断点） | 菜单始终横向展示；按钮隐藏（即使有 JS） |

断点建议：`min-width: 48rem`（768px）起桌面横向导航。键盘 Tab 顺序按 DOM 顺序。所有可交互目标（按钮、导航链接、CTA、筋斗云）渲染盒子 ≥44×44 逻辑像素（可用 padding/min-height/min-width 达成）。

## 4. 筋斗云彩蛋交互契约

| 项 | 契约 |
|----|------|
| 触发器 | `<a id="cloud-egg" class="cloud-egg" href="#home" aria-label="Ride the Somersault Cloud back to top (easter egg)">`，内含 `#px-cloud` 装饰 SVG（`aria-hidden="true" focusable="false"`）与可见文本 `Somersault Cloud ↑` |
| 计数器 | 可见文本 `Somersaults: <span id="cloud-count">0</span>`；初始 0 |
| 状态区 | `<p id="cloud-quip" class="cloud-egg__quip" role="status" aria-live="polite"></p>`；初始空；CSS `min-height: 1.5em` 防布局跳动 |
| 触发（有 JS） | `click` 事件：`event.preventDefault()`；`count += 1`；`cloudCount.textContent = String(count)`；`cloudQuip.textContent = pickQuip(count)`（保留至下一次触发或刷新重置，无自动隐藏超时）；`window.scrollTo({ top: 0, behavior: prefersReducedMotion ? 'auto' : 'smooth' })`；可选 `history.replaceState(null, '', location.pathname + location.search)` 清理 hash；不得写入任何持久化/网络 |
| 触发（无 JS） | 原生锚点跳转 `#home` 返回顶部；`#cloud-count` 保持 `0`；`#cloud-quip` 为空；无错误 |
| 键盘 | `<a>` 原生 Enter 激活（空格按浏览器对链接的默认行为处理即可，不强制）；焦点可见 |
| 减弱动态效果 | `window.matchMedia('(prefers-reduced-motion: reduce)').matches === true` 时即时跳转（`behavior: 'auto'` 或 `window.scrollTo(0, 0)`），台词立即显示，无动画 |
| 已在顶部 | 仍 `count += 1`、显示台词，页面稳定（无异常滚动/布局跳动） |
| 快速连点 | 计数正常自增；文本更新无异常；不抛错；counter 在合理范围内排版不溢出（可允许计数器文本换行或使用 `font-variant-numeric: tabular-nums`） |
| 状态生命周期 | JS 内存变量 `count` 初始 0；刷新/重载重置 0；无 Cookie/localStorage/sessionStorage/网络请求 |
| 台词规则 | 严格实现 `pickQuip(count)`（`content-spec.md` §9.1 表格顺序与 `(count - 2) % 4` 轮换），匹配 `data-model.md` §2.9 |
| 视觉 | 图标仅使用 `currentColor`/灰度；hover/focus 有可见状态；不做无限循环/自动播放动画 |

## 5. 内容与 DOM Hooks 契约（供内容与验证脚本）

| 内容项 | DOM 钩子 / 断言 |
|--------|------------------|
| Persona 标签 | 恰好 3 个 `[data-persona-tag]`，文本与内容规格一致 |
| 技能分类 | `[data-skill-category]` 数量 ≥3 |
| 技能项 | `[data-skill-item]` 数量 ≥8，且每项带 `data-banana-tier` ∈ {1..5}；可见文本含 `N / 5 bananas` |
| 项目卡 | `[data-project-card]` 数量 3–6；每卡含 `<h3>`、简介、2–4 个标签、纯文本状态 `Fictional — coming soon`；子树内无 `<a>`/`href`/URL |
| 信条 | `[data-law]` 数量 3–5，位于 `<ol>` 内 |
| 栖息地 | `[data-habitat-entry]` 数量 4；`#habitat` 子树内无 `<a href>`、无 `http://`/`https://`/`mailto:`/`tel:`、无表单元素 |
| MDPro 推荐块（CR-001） | `[data-mdpro-promo]` 数量 1 且位于 `#manifesto` 内；`h3#mdpro-title` 文本匹配；body 文案匹配 `content-spec.md` §7.2；全站 `<a href>` 外部链接恰好 1 条且位于该块内，`href="https://github.com/bluewukong/MDPro"`、`target="_blank"`、`rel` 含 `noopener` 与 `noreferrer`、可见文本/可访问名称含 `Inspect MDPro on GitHub` 与 `(opens in a new tab)`；其余 `<a>` 均为站内 `#` 锚点；Works/Habitat 子树 `a[href]`=0 |
| 禁用词（逐项断言） | 以下各项出现次数 MUST = 0：`Trae Solo`；旧锚点 ID 作为 `id` 属性（`id="intro"`、`id="setup"`、`id="basic"`、`id="advanced"`、`id="agent"`、`id="mcp"`、`id="examples"`）；`King Kong`；`Donkey Kong`；`Black Myth`；`Lorem ipsum`；`[TBD]`；`TODO`（检查范围：站点四个文件 `index.html`/`style.css`/`app.js`/`favicon.svg` 的源码与渲染文本/元数据） |

英文文案逐字定稿见 `content-spec.md`；实现时 HTML 文本应与之匹配（允许空白/换行折叠与排版引号差异不改变词句，验证脚本以词句/关键片段集合校验）。

## 6. 无障碍与视觉令牌契约

| 类别 | 契约 |
|------|------|
| 对比度 | 正文/标题/链接/按钮文本 ≥ 4.5:1（大号文本 ≥ 3:1）；令牌见 `research.md` D-02（所有文本配对实测 ≥ 7:1） |
| 焦点 | `:focus-visible` 清晰轮廓（≥2px、与背景对比 ≥3:1，可用反白块/描边）；不得 `outline: none` 无替代 |
| 键盘 | 所有交互元素可 Tab 到达；skip link、菜单、导航、CTA、MDPro 外链、筋斗云均可操作；无键盘陷阱 |
| 动效 | `@media (prefers-reduced-motion: reduce)` 下禁用平滑滚动/过渡/关键帧动画 |
| 强制颜色 | `@media (forced-colors: active)` 下边框/焦点使用系统色仍可辨识（如 `ButtonText`/`Highlight`/`CanvasText`）或至少可见轮廓 |
| 色彩 | 仅灰度令牌（R=G=B）；不得使用彩色命名色/彩色 Emoji；单色图标用 `currentColor`，多层灰阶像素头像与 favicon 仅使用灰阶令牌（`#0a0a0a`/`#2e2e2e`/`#8a8a8a`/`#c7c7c7`/`#f7f7f7`/`#ffffff`）；`#737373` 及更暗值不得用于正文文本 |
| 像素风基线（可检查） | 内联 SVG 像素图形 MUST 使用整数网格 `<rect>` 与 `shape-rendering="crispEdges"`；面板/按钮/徽章 MUST 使用直角或硬边边框（`border-radius: 0` 或无圆角）；仅允许硬边偏移阴影（如 `box-shadow: 4px 4px 0`），MUST NOT 使用模糊阴影或平滑渐变；标题/UI 使用系统等宽字体栈；`favicon.svg` 使用 16×16 像素网格 + `shape-rendering="crispEdges"` |
| 目标尺寸 | 按钮、导航链接、CTA、MDPro 外链、筋斗云等可交互元素 ≥ 44×44 逻辑像素 |
| 响应式 | 320/375/768/1280/1440 逻辑像素宽度无横向滚动、无内容截断；200% 文本缩放不破版；`overflow-wrap: anywhere` 处理长词 |
| 语言/语义 | `lang="en"`；装饰图标 `aria-hidden="true" focusable="false"`；角色头像 `role="img"` + 英文 `aria-label`；菜单 `aria-expanded`/`aria-controls`；状态区 `role="status" aria-live="polite"` |
| 性能/隐私 | 核心四文件未压缩总字节 ≤ 307,200 bytes（300 KiB）；0 外部运行时请求；0 控制台错误；0 Cookie/Storage；0 表单/输入采集 |

## 7. 元数据契约

`<head>` 必须包含 `content-spec.md` §2 全部字段：`charset`、`viewport`、`title`、`description`、`canonical`、`og:type`、`og:url`、`og:site_name`、`og:title`、`og:description`、`twitter:card`、`twitter:title`、`twitter:description`、`theme-color="#0a0a0a"`、`icon=favicon.svg`；全部英文；无 `og:image`；无旧教程字样；不引用外部资源。

## 8. 验证契约映射

| 契约条目 | 验证方式 |
|----------|----------|
| §1 资源/唯一 MDPro 外链例外/其余外链 0/无存储 API/无表单 | `scripts/verify-site.py` 静态扫描（URL 计数/锚点/属性） + 浏览器 Network/DevTools 检查 |
| §2 ID/标题/地标/skip link/§2.4 MDPro 块 | `scripts/verify-site.py` HTMLParser 断言 + 屏幕阅读器手工巡检 + 浏览器点击验证 |
| MDPro 推荐块点前零外域请求（SC-013） | 浏览器 Network 面板 / CDP 请求跟踪 + verify 脚本资源断言 |
| §3 导航/菜单/无 JS | verify 脚本锚点解析 + quickstart 手工（禁用 JS、键盘、Escape、视口） |
| §4 筋斗云 | verify 脚本 DOM 初始状态断言 + quickstart 交互/无 JS/reduced-motion/顶部/连点验收（SC-010） |
| §5 内容/hooks/禁用词 | `scripts/verify-site.py` 计数与文本断言 + 人工对照 `content-spec.md` |
| §6 视觉/无障碍/尺寸/预算 | verify 脚本静态色彩/字节/对比度检查 + quickstart §4.8 人工渲染灰度与像素风基线抽查 + Lighthouse/axe 审计（SC-004~SC-008） |
| §7 元数据 | verify 脚本 `meta` 解析 + 线上/本地标题核对（SC-011） |

**Version**: 1.1.0 | **Date**: 2026-12-26
