# Phase 0 Research — 001-gorilla-programmer-site

**Date**: 2026-12-26
**Input**: `.specify/specs/001-gorilla-programmer-site/spec.md` and `.specify/memory/constitution.md` v1.0.0
**Status**: Complete — 0 个 `NEEDS CLARIFICATION` 遗留

## 1. 调研范围与结论概览

本阶段无未决的 `NEEDS CLARIFICATION`（spec.md 已通过 clarify 5 题与 constitution 收敛）。调研聚焦于技术选型、设计系统、可访问性/渐进增强模式、内容规格化、验证工具与发布方式，确保每个决定同时满足 FR-001 ~ FR-023、SC-001 ~ SC-013（含 CR-001 MDPro 推荐块）与宪法五条原则（v1.1.0）。

| 编号 | 决策主题 | 结论 | 主要对应需求 |
|------|----------|------|--------------|
| D-01 | 技术栈与文件结构 | 静态 HTML5 + 单 `style.css` + 小体积 `app.js` + `favicon.svg`，零构建 | 宪法 I；FR-001、FR-018 |
| D-02 | 配色与设计令牌 | 纯灰度令牌（R=G=B）+ 深色单色底，对比度全部 ≥ AA | D7/Q2；FR-012、FR-014 |
| D-03 | 像素视觉资产 | 内联 SVG `<symbol>` 像素图形（`shape-rendering="crispEdges"`）+ `currentColor`，无位图/Emoji | 宪法 I/II；FR-002、FR-004、FR-012 |
| D-04 | 字体与排版 | 系统等宽字体栈 + `clamp()` 流式字号，零外部字体请求 | 宪法 I/IV；FR-013、FR-018 |
| D-05 | 导航与锚点偏移 | 原生锚点 + `scroll-padding-top`；JS 渐进增强折叠菜单，无 JS 默认展开 | FR-010、FR-013、FR-014、FR-017 |
| D-06 | 彩蛋（筋斗云）实现模式 | 单个 `<a href="#home" id="cloud-egg">`，无 JS 为原生锚点，有 JS 增强滚动/计数/台词/播报 | FR-010、FR-015、FR-017 |
| D-07 | 元数据与分享预览 | 英文 title/description + OG/Twitter 基础字段 + 自引用 canonical/og:url；不做位图 og:image | FR-016、SC-011 |
| D-08 | 内容规格与文案基线 | `content-spec.md` 作为唯一英文文案来源，HTML 文本逐字一致 | Q5；FR-005~FR-009、FR-021、FR-022 |
| D-09 | 验证方式与工具 | Python 标准库 `scripts/verify-site.py` + `quickstart.md` 手工/浏览器审计；不引入 npm 依赖 | 宪法 IV/V；SC-002~SC-010 |
| D-10 | 发布方式 | GitHub Pages `main` 分支根目录 + `.nojekyll`；仓库公开/Pages 开关由负责人操作 | D4-A；FR-019、SC-011 |

---

## 2. 决策详情

### D-01 技术栈与文件结构

- **Decision**: 仓库根目录维护 `index.html`、`style.css`、`app.js`、`favicon.svg`、`.nojekyll`，验证脚本放 `scripts/verify-site.py`，更新 `README.md`；不引入任何运行时依赖与构建步骤。
- **Rationale**: 符合宪法 I 的零构建、零外域请求与 ≤307,200 bytes（300 KiB）预算；单页规模下分离结构/样式/脚本便于审查与验证脚本定位；`.nojekyll` 跳过 Jekyll 处理，确保纯静态直出；`app.js` 独立文件便于浏览器缓存、语法检查与任务拆分。
- **Alternatives considered**:
  - 内联 JS/CSS 到 `index.html`：更少请求，但单文件超 40 KB 难维护、验证定位困难；已选独立文件。
  - Astro/Hugo/VitePress 等 SSG：仅 1 页展示站，引入 Node 工具链与构建部署复杂度，违反 YAGNI 与零构建原则；拒绝。
  - React/Vue SPA：体积大、SEO/无 JS 降级复杂、违背纯静态最小化；拒绝。

### D-02 配色与设计令牌（纯灰度、深色底）

- **Decision**: 在 `style.css` 的 `:root` 定义纯灰度令牌（所有颜色 R=G=B）：
  - 背景：`--bg: #0a0a0a`；`--surface: #121212`；`--surface-alt: #181818`
  - 边框：`--border: #2e2e2e`；`--border-strong: #4a4a4a`（非文本装饰）
  - 像素插画灰阶：`--gray-550: #8a8a8a`（毛色/鼻梁填充，仅用于非文本像素图形；对 `#0a0a0a` 对比度约 5.4:1）
  - 文本：`--text: #ededed`；`--text-strong: #f7f7f7`；`--text-muted: #a3a3a3`；`--secondary: #c7c7c7`（可选次级文本）；`--white: #ffffff`
  - 反白控件：`--on-invert: #0a0a0a`（用于 `#f7f7f7` 高亮按钮/焦点块）
  - `meta theme-color` = `#0a0a0a`；全站不提供浅色主题或切换。
  - 实测对比度（WCAG 相对亮度计算）：
    | 前景 | 背景 | 对比度 | 用途 |
    |------|------|--------|------|
    | `#f7f7f7` | `#0a0a0a` | 18.48:1 | 主标题 |
    | `#ededed` | `#0a0a0a` | 16.91:1 | 正文 |
    | `#c7c7c7` | `#0a0a0a` | 11.71:1 | 次级文本（可选） |
    | `#a3a3a3` | `#0a0a0a` | 7.85:1 | 弱化文本（≥AA） |
    | `#a3a3a3` | `#121212` | 7.43:1 | 卡片弱化文本 |
    | `#a3a3a3` | `#181818` | 7.04:1 | 卡片弱化文本 |
    | `#ffffff` | `#0a0a0a` | 19.80:1 | 强调/焦点 |
    | `#0a0a0a` | `#f7f7f7` | 18.48:1 | 反白按钮文本 |
  - `--text-muted` 之外更暗的 `#737373`（4.18:1）**不得用于正文文本**，仅可用于非文本装饰/图形边框（维持 AA）。
- **Rationale**: 严格满足 D7 黑白灰与 FR-012 无彩色相要求；既有暗色像素风基因被保留但修正了原 `#0d1117` 轻微偏蓝的问题（改为纯灰）；所有文本对比度 ≥ 7:1，远超 AA 4.5:1。
- **Alternatives considered**:
  - 沿用 `#0d1117`：R=13,G=17,B=23 非纯灰，违反 SC-004 的“无彩色相”判定；拒绝。
  - 浅色纸白主题 / 双主题切换：clarify Q2 已否决（Option A 仅深色单色）；拒绝。
  - CSS `filter: grayscale(1)` 强行去色：会误伤灰度不足的源色且不可控，验证脚本也无法静态约束；拒绝。

### D-03 像素视觉资产（单色内联 SVG）

- **Decision**: 在 `index.html` 内放置一个内联 SVG sprite（`aria-hidden="true"` 的 `<svg>` 定义 `<symbol>`），使用 16×16 / 32×32 像素网格的 `<rect>` 形状与 `shape-rendering="crispEdges"`；单色图标用 `fill="currentColor"`，多层灰阶像素头像（CR-002）仅使用 D-02 灰阶令牌，通过 `<use href="#...">` 复用：
  - `#px-gorilla`（Hero 大头像 + 导航品牌小图标，像素大猩猩头像/连帽程序员轮廓）
  - `#px-banana`（技能等级 1–5 刻度图标）
  - `#px-cloud`（筋斗云彩蛋图标）
  - `#px-staff`（可选装饰金箍棒分隔线/信条前缀）
  - 外加 `favicon.svg`：独立文件，16×16 像素网格的多灰阶大猩猩头（CR-002；仅使用灰阶令牌 `#0a0a0a`/`#2e2e2e`/`#8a8a8a`/`#c7c7c7`/`#f7f7f7`/`#ffffff`，全部 R=G=B）。
  - 不使用任何彩色 Emoji（含 🦍🍌☁ 等）；不引入位图 PNG/JPG。
- **Rationale**: 内联 SVG 用 `currentColor` 自动继承灰度令牌、可无损缩放、体积小、可被验证脚本静态检查颜色；`role="img"` + `aria-label` 可为角色图提供英文替代文本，装饰图标统一 `aria-hidden="true" focusable="false"`。
- **Alternatives considered**:
  - CSS `box-shadow` 像素画：冗长、难以维护与定位、无障碍处理复杂；拒绝。
  - 彩色 Emoji：直接违反 FR-012；拒绝。
  - 外链图片/图库：引入外部请求与版权问题；拒绝。
  - 二进制 PNG 头像：体积大、非文本难审查、需生成工具；拒绝。

### D-04 字体与排版

- **Decision**: 使用系统等宽字体栈 `ui-monospace, "Cascadia Mono", "Cascadia Code", "SFMono-Regular", Consolas, "Liberation Mono", "Courier New", monospace`；标题用 `clamp()` 流式字号（如 `clamp(2.5rem, 8vw, 5.5rem)`），正文基础 16px（1rem）以上，行高 1.6–1.7；装饰性标题可用大写 + 字距营造像素感。
- **Rationale**: 零外部字体请求、离线/弱网可用、符合宪法 I/IV；等宽字体强化程序员终端像素气质。
- **Alternatives considered**: Google Fonts 像素字体（如 Press Start 2P）——外部请求、隐私/性能/离线风险且违反零外域请求；拒绝。自托管 woff2——增加二进制资产与体积（预算 307,200 bytes / 300 KiB）；拒绝。

### D-05 导航、锚点偏移与无 JS 降级

- **Decision**:
  - 语义结构：`<a class="skip-link" href="#main-content">` → `<header class="site-header">`（含品牌链接 `href="#home"`、`<button class="nav-toggle" type="button" hidden aria-controls="primary-nav" aria-expanded="false">Menu</button>`、`<nav id="primary-nav" aria-label="Primary">` 6 个锚点）→ `<main id="main-content" tabindex="-1">` 内含 `#home` `#about` `#skills` `#works` `#manifesto` `#habitat` 六个 `<section>` → `<footer id="footer">`。
  - 锚点偏移：`html { scroll-padding-top: 6rem; }`（按实际 sticky header 高度校准），保证目标标题不被顶栏遮挡。
  - 平滑滚动：仅在 `@media (prefers-reduced-motion: no-preference)` 下设置 `scroll-behavior: smooth`；减弱动态效果时即时跳转。
  - 无 JS 降级：HTML 中导航列表默认可见；菜单按钮带 `hidden` 属性；`app.js` 加载成功后给 `<html>` 加 `js` 类、移除按钮 `hidden` 并启用折叠样式（`html.js .nav-toggle` 显示，`html.js .nav-list` 默认隐藏，展开时显示）。
  - 无障碍菜单交互：按钮 `aria-expanded` 随开合切换；`Escape` 关闭并归还焦点；点击菜单内链接后关闭；焦点样式可见；不创建焦点陷阱。
  - 顶栏在窄屏 sticky 但高度受控；页面提供品牌链接作为返回顶部替代路径（唯一专用“返回顶部”控件为页脚筋斗云，符合 FR-010）。
- **Rationale**: 原生锚点与 `<a>` 是无 JS 下最可靠、最可访问的方案；`hidden` + `js` 类的组合避免“无 JS 时按钮无法工作”的无障碍陷阱。
- **Alternatives considered**: checkbox hack 折叠菜单——缺乏 ARIA `aria-expanded` 语义且键盘操作体验差；拒绝。纯 JS 渲染导航——破坏无 JS/SEO；拒绝。`scroll-margin-top` 逐节设置——重复且易漏，`scroll-padding-top` 统一直观；已选后者并补充目标兼容。

### D-06 筋斗云彩蛋（Somersault Cloud）交互模式

- **Decision**:
  - 页脚放唯一触发器 `<a id="cloud-egg" class="cloud-egg" href="#home" aria-label="Ride the Somersault Cloud back to top (easter egg)">`，内含 `#px-cloud` 图标（`aria-hidden`）与可见文本 `Somersault Cloud ↑`；旁边显示 `Somersaults: <span id="cloud-count">0</span>`。
  - 反馈区 `<p id="cloud-quip" class="cloud-egg__quip" role="status" aria-live="polite"></p>`，CSS 预留 `min-height` 避免出现台词时布局跳动；初始为空。
  - 有 JS 时：`click` 事件 `preventDefault()`，`count += 1`，更新 `#cloud-count` 文本为数字；按 `content-spec.md` §9.1 规则选择台词写入 `#cloud-quip`（台词保留至下一次触发或刷新，无自动隐藏超时）；通过 `window.scrollTo({ top: 0, behavior: prefersReducedMotion ? 'auto' : 'smooth' })` 回到顶部；通过 `history.replaceState` 清理/不写入无关 hash（避免 `#home` 污染历史；若浏览器不支持则忽略）。
  - 减弱动态效果：立即 `scrollTo(0,0)`，台词即时出现，无动画/滚动平滑。
  - 已在顶部触发：同样计数、显示台词，不产生布局/滚动异常。
  - 无 JS：触发器的 `href="#home"` 原生跳回顶部；`Somersaults: 0` 静态显示；`#cloud-quip` 为空；无脚本错误。
  - 状态仅存于 `app.js` 内存变量，刷新/重载归零；不写 Cookie/`localStorage`/`sessionStorage`，不发网络请求。
  - 快速连点：计数器为普通整数自增；台词选择函数纯函数化、无 DOM 抖动（仅更新既有节点文本）。
- **Rationale**: 同时满足 FR-010（返回顶部）与 FR-015（唯一彩蛋）、无 JS 原生锚点降级、键盘 Enter/空格原生激活 `<a>`、`aria-live="polite"` 播报；无需额外按钮或数据持久化。
- **Alternatives considered**: 用 `<button>` + JS 滚动——无 JS 时完全失效；拒绝。香蕉/蟠桃计数器——clarify Q3 已选筋斗云 Option D；拒绝。基于 hash 或本地存储计数——违反无持久化要求；拒绝。Konami 秘技——可发现性/触屏弱；拒绝。

### D-07 分享元数据与 SEO

- **Decision**: `index.html` `<head>` 包含：
  - `<html lang="en">`、`meta charset="utf-8"`、`meta name="viewport" content="width=device-width, initial-scale=1"`
  - `<title>Blue Monkey — Programmer Wukong | Gorilla Programmer</title>`
  - `<meta name="description" content="...（见 content-spec.md §2）">`
  - `<link rel="canonical" href="https://bluewukong.github.io/">`
  - Open Graph：`og:type=website`、`og:url=https://bluewukong.github.io/`、`og:site_name=Blue Monkey — Programmer Wukong`、`og:title`、`og:description`
  - Twitter：`twitter:card=summary`、`twitter:title`、`twitter:description`
  - `<meta name="theme-color" content="#0a0a0a">`
  - `<link rel="icon" href="favicon.svg" type="image/svg+xml">`
  - 不设 `og:image`（避免二进制/外部资产）；分享预览以标题/摘要文本 + favicon 为主。所有元数据为英文且不含旧教程字样。
- **Rationale**: 满足 FR-016 基础分享能力、SC-011 标题/描述验证；自引用 `https://bluewukong.github.io/` 文本不出现在 `<a href>` 中；全站 `<a>` 外链仅 CR-001 的 MDPro 推荐链接 1 条（见 D-11），其余零外链。
- **Alternatives considered**: 生成 PNG `og:image`——需要二进制资产或图像工具，超出最小化原则且非 spec 强制；暂不做（Deferred/低影响）。JSON-LD 结构化数据——无搜索富结果刚需，非必需；省略。

### D-08 内容规格（英文虚构文案）治理

- **Decision**: 新建 `.specify/specs/001-gorilla-programmer-site/content-spec.md` 作为 Q5 约定的内容规格：逐段锁定全部英文文案（Meta、导航、Hero、About、Skills 3 类 12 项及 1–5 香蕉刻度、Works 4 张虚构卡、Manifesto 5 条、Habitat 4 条纯文本、页脚与筋斗云台词规则、无障碍标签）。实现时 `index.html` 文本必须逐字一致；任何改动先改 `content-spec.md` 并同步 spec 相关条目。
- **Rationale**: 满足 FR-021（无占位、完整定稿）、FR-022（文案可追溯、负责人 GATE-3 审阅）、Q5 Option A；把内容从代码中“先规格后实现”，便于 tasks 拆分与验证。
- **Alternatives considered**: 文案散落在 `index.html` 里边写边定——不可评审、易漂移；拒绝。使用 Lorem ipsum 占位——违反 FR-021；拒绝。

### D-09 验证工具与命令（零依赖）

- **Decision**:
  - 新增 `scripts/verify-site.py`（仅 Python 3 标准库：`html.parser`、`re`、`pathlib`、`sys`、`urllib.parse`）：校验 UTF-8、必需 ID/地标/标题层级、导航 ≤6 且锚点全部可解析、外部 `<a href>` 恰好 1 条且仅为 CR-001 MDPro 推荐链接（其余为 `#` 锚点；仅允许自引用 meta URL 与 SVG `xmlns` 字符串）、可见文本/元数据无中文与无彩色 Emoji、`style.css` 与内联属性仅灰度色值、核心资源总量 ≤307,200 bytes（300 KiB）、内容数量约束（`data-skill-category` ≥3、`data-skill-item` ≥8、`data-project-card` 3–6、`data-law` 3–5、`data-persona-tag` =3、`data-habitat-entry` 4）、旧教程残留为 0、彩蛋触发器存在且 `href="#home"`、无外部 `src`/`href` 资源引用；退出码非 0 表示失败。
  - `quickstart.md` 定义本地服务命令（`python -m http.server 8000`）、验证脚本命令、手工验收矩阵（映射 SC-001~SC-013）、浏览器 DevTools 审计（Lighthouse 四项 ≥90、axe/可访问性、键盘旅程、禁用 JS、reduced motion、五档视口、强制颜色）与线上探测命令（`curl -I` / PowerShell `Invoke-WebRequest`）。
  - 不安装 npm/Playwright/Lighthouse CLI 为硬依赖；若本机已有 Chrome DevTools 即用它导出报告。
- **Rationale**: 符合宪法 I（零构建）与 IV/V（可验证）；脚本随仓库版本化、在 Windows PowerShell 与 macOS/Linux 均可运行；无网络依赖适合离线验收。
- **Alternatives considered**: Node + Playwright/Lighthouse CI——引入 npm 依赖与浏览器下载，超出轻量原则；作为可选手工工具保留但不进仓库依赖；拒绝作为硬性要求。纯手工验收——不可重复、易漏；保留手工补充但不作为唯一手段。

### D-10 发布方式（GitHub Pages）

- **Decision**: 目标发布为 GitHub Pages 用户站点 `https://bluewukong.github.io/`：仓库公开（或确认套餐支持私有 Pages）后，由负责人在 Settings → Pages → Deploy from a branch 选 `main` / `/(root)`；根目录放 `.nojekyll` 跳过 Jekyll；HTTPS 使用平台默认证书。验收命令：`curl -I https://bluewukong.github.io/` 期望 `HTTP/2 200` 且返回的 `index.html` 标题/H1 为新站内容、旧教程标题为 0。若负责人尚未操作平台设置，本地验收（SC-001~SC-010、SC-012）照常通过，SC-011 标注 **blocked** 并在 GATE-6 记录。
- **Rationale**: 满足 D4-A、FR-019；不引入 Actions 工作流以保持零 CI 复杂度；`.nojekyll` 避免无关的 Jekyll 构建差异。
- **Alternatives considered**: GitHub Actions Pages 工作流——对纯静态直发无额外价值且增加配置面；拒绝。Cloudflare Pages/Vercel——偏离“GitHub Pages 项目”定位（D4-A）；拒绝。

### D-11 CR-001：MDPro 趣味推荐块（2026-12-26，owner 变更请求）

- **Decision**: 在 `#manifesto` 板块 `<ol class="law-list">` 之后新增 `<aside class="mdpro-promo" data-mdpro-promo aria-labelledby="mdpro-title">` 推荐块（不新增 `<section>`/导航项），英文趣味文案见 `content-spec.md` §7.2（标题 `Even a Gorilla Has to Read the Docs`，正文用“banana for your documentation”类比，基于 MDPro README 事实：只读 Markdown 阅读器、双击 `.md` 即读、无编辑/无资料库/无网络依赖）；链接复用 `.btn.btn--primary` 样式，唯一外链 `https://github.com/bluewukong/MDPro`，`target="_blank"` + `rel="noopener noreferrer"`，可见文本/可访问名称含 `(opens in a new tab)`。
- **Rationale**: 符合负责人“有趣地推荐 MDPro”的请求与 Blue Monkey 人设；放在 Manifesto 末尾自然衔接“Gorilla Coding Laws → 推荐工具”，不改变 6 导航/7 区域结构与无 JS 可用性；仅新增 1 条外链且明确披露新标签页，点击前零外域请求，不引入 MDPro 任何外部资源；同步修订宪法 v1.0.0 → v1.1.0（MINOR：仅此 1 条窄例外，原则 II/IV 与验证条款更新）。
- **Alternatives considered**: 新增独立 MDPro section/导航项——会破坏 6 导航/7 区域约束与 SC-002；拒绝。放到 Works 作为“真实项目卡”——与 Works 全虚构/无链接规则冲突且破坏“所有项目均为虚构”文案；拒绝。Habitat 内加入外链——与 Habitat 纯文本无链接规则冲突；拒绝。加载 MDPro 徽章/截图——引入外部资源请求与版权/体积风险；拒绝。

---

## 3. 未决事项（均为实现/运营层，不阻塞 plan → tasks）

| 项 | 归属 | 处理 |
|----|------|------|
| 具体像素 SVG 坐标路径精修（头像/云/香蕉细节） | Implement | 按 D-03 像素网格原则实现，GATE-6 视觉验收 |
| Lighthouse 审计截图/报告文件名 | Implement/quickstart | 按 quickstart 命名 `lighthouse-mobile.*` / `lighthouse-desktop.*` 存档于验收记录 |
| 仓库公开 + Pages 开关操作时间 | 负责人 | GATE-6 前确认；SC-011 可标 blocked |
| `og:image` 位图 | Deferred（低影响） | 不在本期范围；如后续需要另立 feature |

## 4. 结论

所有技术上下文未知项已消除（0 个 `NEEDS CLARIFICATION`）。设计与内容方案均通过宪法五条原则复核，可进入 Phase 1 产出 `data-model.md`、`contracts/ui-contract.md`、`quickstart.md` 并回填 `plan.md`。

**Version**: 1.0.0 | **Date**: 2026-12-26
