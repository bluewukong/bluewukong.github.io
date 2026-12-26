# Content Specification — 001-gorilla-programmer-site

| 字段 | 内容 |
|------|------|
| 阶段 | Plan 内容规格（Q5 Option A / FR-022） |
| 日期 | 2026-12-26 |
| 状态 | ⏳ 待负责人在 GATE-3 审阅定稿 |
| 约束 | **全部为英文用户可见文案**；实现时 `index.html` 文本必须逐字一致；任何增删改先改本文件并同步 `spec.md` 对应条目 |
| 术语规范 | 主称号 `Blue Monkey`；别名 `Programmer Wukong`；物种 `gorilla`（`Monkey` 仅作自嘲昵称） |
| 角色设定 | 纯虚构蓝色大猩猩程序员；无真实个人信息；无外部链接/邮箱/表单；幽默 6 : 干货 4 |

> 编辑约定：`⟦sentence⟧` 仅用于说明分段，实际 HTML 不含该符号。英文引号统一使用排版引号或直引号皆可，但 `scripts/verify-site.py` 与实现须以本文件文本为基准（标点差异需回写本文件）。

## 1. 品牌与全局文案

| 键 | 英文定稿 |
|----|----------|
| `brand.name` | Blue Monkey |
| `brand.alias` | Programmer Wukong |
| `brand.mark` | BLUE MONKEY |
| `skipLink` | Skip to main content |
| `nav.ariaLabel` | Primary |
| `nav.items` | Home · About · Skills · Works · Manifesto · Habitat（对应 `#home` `#about` `#skills` `#works` `#manifesto` `#habitat`） |
| `nav.toggleLabel` | Menu |
| `nav.toggle.ariaLabel` | Toggle navigation menu |
| `brand.link.ariaLabel` | Blue Monkey — home（仅作为 Home 板块锚点；不承担 back-to-top 语义） |
| `main.ariaLabel`（可选） | (not required; `<main id="main-content" tabindex="-1">`) |
| `footer.copyright` | © 2026 Blue Monkey / Programmer Wukong. A fictional character showcase. No monkeys were promoted to management. |

## 2. Head 元数据与分享

| 字段 | 值 | 约束 |
|------|-----|------|
| `<html lang>` | `en` | — |
| `<title>` | `Blue Monkey — Programmer Wukong \| Gorilla Programmer` | 唯一，英文，无旧教程字样 |
| `meta description` | `Meet Blue Monkey, a.k.a. Programmer Wukong — a fictional blue gorilla programmer who ships strong code and leaps 10,800 li in one somersault.` | ≤160 字符 |
| `canonical` | `https://bluewukong.github.io/` | 唯一站外 URL 文本，非 `<a>` |
| `og:type` | `website` | — |
| `og:url` | `https://bluewukong.github.io/` | 同 canonical |
| `og:site_name` | `Blue Monkey — Programmer Wukong` | — |
| `og:title` | 同 `<title>` | — |
| `og:description` | 同 meta description | — |
| `twitter:card` | `summary` | — |
| `twitter:title` | 同 `<title>` | — |
| `twitter:description` | 同 meta description | — |
| `theme-color` | `#0a0a0a` | 纯灰度 |
| `favicon` | `favicon.svg`（`type="image/svg+xml"`） | 仅黑白灰像素大猩猩头 |
| `og:image` | **不设置** | 见 research D-07 |

## 3. Hero（`<section id="home" aria-labelledby="home-title">`）

| 键 | 英文定稿 |
|----|----------|
| `hero.eyebrow`（装饰 `aria-hidden="true"`） | `// FICTIONAL GORILLA PROGRAMMER` |
| `hero.h1`（`id="home-title"`，页面唯一 `<h1>`） | `Blue Monkey` |
| `hero.alias`（副标题，非 heading） | `Programmer Wukong` |
| `hero.slogan`（Slogan） | `Strong code. Quick wit. 10,800 li per somersault.` |
| `hero.intro` | `A fictional blue gorilla who writes code, guards the banana grove, and occasionally mistakes a bug report for a banana.` |
| `hero.ctaPrimary.label` | `Explore the Grove` |
| `hero.ctaPrimary.href` | `#about` |
| `hero.ctaSecondary.label` | `Find My Habitat` |
| `hero.ctaSecondary.href` | `#habitat` |
| `hero.figure.alt`（SVG `role="img"` 的英文替代文本） | `Pixel-art portrait of Blue Monkey, a fictional blue gorilla programmer` |
| `hero.facts`（`<dl>` 4 项 quick facts） | **Species** — `Gorilla (self-proclaimed monkey)`；**Role** — `Full-stack jungle engineer`；**Signature move** — `10,800 li per somersault`；**Fuel** — `Bananas, black coffee, clean logs` |

## 4. About（`<section id="about" aria-labelledby="about-title">`）

| 键 | 英文定稿 |
|----|----------|
| `about.label`（`aria-hidden="true"`） | `01 // ABOUT` |
| `about.h2`（`id="about-title"`） | `Meet the Gorilla Behind the Keyboard` |
| `about.p1` | `Blue Monkey is a fictional blue gorilla programmer with a suspiciously strong grip on both a keyboard and a banana. His friends call him a monkey. He stopped correcting them years ago. His full title, Programmer Wukong, is a playful nod to the classic Monkey King legend — reimagined here as a grumpy-but-friendly ape who debugs in the jungle.` |
| `about.p2` | `By day, he turns curiosity and black coffee into working software. By night, he guards the banana grove from queue overflows, merge conflicts, and anyone who says "it works on my machine." His mission is simple: keep the forest's code strong, readable, and slightly funnier than necessary.` |
| `about.p3` | `Everything on this page is fiction. No real human, ape, or monkey was consulted, employed, or mildly inconvenienced in the making of this website.` |
| `about.tags`（恰好 3 个 `<li data-persona-tag>`，全大写） | `RELENTLESSLY CURIOUS`；`BANANA-POWERED`；`CALM IN A CRASH` |

## 5. Skills（`<section id="skills" aria-labelledby="skills-title">`）

| 键 | 英文定稿 |
|----|----------|
| `skills.label`（`aria-hidden="true"`） | `02 // SKILLS` |
| `skills.h2`（`id="skills-title"`） | `The Skills Grove` |
| `skills.intro` | `Every skill is rated from 1 to 5 bananas — five being "can do it with one hand while holding a snack."` |
| 评分渲染规则 | 每项展示 5 个像素香蕉图标（前 N 个填充、其余空心，`aria-hidden="true"`）+ 可见英文文本 `N / 5 bananas`（如 `4 / 5 bananas`）；不得仅靠颜色/填充传递等级；`li` 或条目容器带 `data-skill-item` 与 `data-banana-tier="N"` |

### 5.1 技能分类与等级（3 类，共 12 项）

| 分类（`<h3>`，容器 `data-skill-category`） | 技能（`data-skill-item`） | 等级（1–5） | 可见评分文本 |
|---|---|---|---|
| Languages & Runtimes | JavaScript | 4 | `4 / 5 bananas` |
| Languages & Runtimes | Python | 4 | `4 / 5 bananas` |
| Languages & Runtimes | SQL | 3 | `3 / 5 bananas` |
| Languages & Runtimes | Bash | 3 | `3 / 5 bananas` |
| Tools & Craft | Git | 5 | `5 / 5 bananas` |
| Tools & Craft | Debugging | 4 | `4 / 5 bananas` |
| Tools & Craft | Testing & Quality Gates | 3 | `3 / 5 bananas` |
| Tools & Craft | Terminal Sorcery | 4 | `4 / 5 bananas` |
| Gorilla Powers | Bug Spotting | 5 | `5 / 5 bananas` |
| Gorilla Powers | Code Review Roar | 4 | `4 / 5 bananas` |
| Gorilla Powers | Sprint Planning Stamina | 3 | `3 / 5 bananas` |
| Gorilla Powers | Banana Inventory Management | 5 | `5 / 5 bananas` |

### 5.2 技能项可访问文本

- 每项可见评分文本 `N / 5 bananas` 直接可读；可选补充视觉隐藏文本 `Rated N out of 5 bananas`（若实现则英文且一致）。
- 图标 `aria-hidden="true" focusable="false"`。

## 6. Works（`<section id="works" aria-labelledby="works-title">`）

| 键 | 英文定稿 |
|----|----------|
| `works.label`（`aria-hidden="true"`） | `03 // WORKS` |
| `works.h2`（`id="works-title"`） | `Fictional Projects from the Grove` |
| `works.intro` | `Every project below is invented for this character. There are no links, downloads, or repos — only jungle flavor.` |
| 状态标签（所有卡片统一，纯文本 `<span>`，非链接） | `Fictional — coming soon` |

### 6.1 虚构项目卡片（4 张，容器 `data-project-card`）

| # | 项目名（`<h3>`） | 简介（1–2 句英文） | 标签（2–4 个） | 状态（纯文本） |
|---|---|---|---|---|
| 1 | `BananaDB` | `A key-value store that forgets nothing — except where it buried the keys. Queries return in O(1), or your banana back.` | `Database` · `Snack-Driven` · `Fictional` | `Fictional — coming soon` |
| 2 | `ApeScript` | `A programming language where every error message ends with a reassuring grunt. Semicolons are optional; bananas are mandatory.` | `Language` · `Prototype` · `Tabs vs. Spaces` | `Fictional — coming soon` |
| 3 | `Jungle CI` | `A build pipeline so fast it finishes before you press Enter. It only fails when the vine is slippery.` | `Automation` · `Pipelines` · `Fictional` | `Fictional — coming soon` |
| 4 | `VineOps` | `Monitoring dashboards for every leaf in the canopy. Alerts you the moment something swings in production.` | `DevOps` · `Monitoring` · `Fictional` | `Fictional — coming soon` |

**规则**：卡片子树内不得出现 `href`、`<a>`、`<button>`；不得出现任何 URL。

## 7. Manifesto（`<section id="manifesto" aria-labelledby="manifesto-title">`）

| 键 | 英文定稿 |
|----|----------|
| `manifesto.label`（`aria-hidden="true"`） | `04 // MANIFESTO` |
| `manifesto.h2`（`id="manifesto-title"`） | `The Gorilla Coding Laws` |
| `manifesto.intro` | `Five rules carved into the oldest tree in the grove.` |

### 7.1 信条条目（`<ol>`，5 条，每条 `<li data-law>`）

1. `Readability beats cleverness. Clever code is a riddle; readable code is a tool.`
2. `Test the path you fear most. That is where the bugs throw bananas.`
3. `Small commits, clear messages. Future you has a terrible memory.`
4. `Never blame the intern — especially when the intern is past you.`
5. `Be kind in code review. The code cannot defend itself.`

### 7.2 MDPro 推荐块（Change Request CR-001，owner 2026-12-26）

> 位置：`#manifesto` 板块内、信条 `<ol>` 之后；容器 `<aside class="mdpro-promo" data-mdpro-promo aria-labelledby="mdpro-title">`；不新增 `<section>`/导航项。全站唯一外部 `<a>` 链接位于此块内；无外部脚本/样式/图标等运行时资源。

| 键 | 英文定稿 / 属性 |
|----|-----------------|
| `mdpro.eyebrow`（装饰 `aria-hidden="true"`） | `// FIELD-TESTED TOOL` |
| `mdpro.h3`（`<h3 id="mdpro-title">`） | `Even a Gorilla Has to Read the Docs` |
| `mdpro.body` | `When Blue Monkey is buried in Markdown, he opens MDPro — a read-only Markdown reader built for the AI coding era. Double-click a .md file, read it cleanly, close it. No editing, no library, no fuss. Think of it as a banana for your documentation.` |
| `mdpro.link.label`（可见文本） | `Inspect MDPro on GitHub` |
| `mdpro.link.hint`（可见文本，紧随 label，提示新标签页） | `(opens in a new tab)` |
| `mdpro.link.accessibleName`（链接可访问名称 = label + hint） | `Inspect MDPro on GitHub (opens in a new tab)` |
| `mdpro.link.href` | `https://github.com/bluewukong/MDPro` |
| `mdpro.link.target` | `_blank` |
| `mdpro.link.rel` | `noopener noreferrer` |
| `mdpro.link.class`（复用按钮样式） | `btn btn--primary mdpro-promo__link` |

**规则**：
- 文案 MUST 为英文、幽默且符合 Blue Monkey 人设，MUST 准确描述 MDPro（Markdown 只读阅读器，面向 AI coding era；双击 `.md` 即可阅读；无编辑/无资料库/无网络依赖），MUST NOT 虚构功能。
- 链接 MUST 为全站唯一外部 `<a>`：`href` 精确为 `https://github.com/bluewukong/MDPro`，带 `target="_blank"` 与 `rel="noopener noreferrer"`，可见文本包含 `Inspect MDPro on GitHub` 与 `(opens in a new tab)`；键盘焦点可见、≥44×44 逻辑像素。
- 无 JS 时该链接仍为普通 `<a>` 可用；点击前 MUST NOT 发起任何外域网络请求（站点运行时不加载 MDPro 资源）。
- 其余区域（Works、Habitat、页脚等）MUST 继续零外链。

## 8. Habitat（`<section id="habitat" aria-labelledby="habitat-title">`）

| 键 | 英文定稿 |
|----|----------|
| `habitat.label`（`aria-hidden="true"`） | `05 // HABITAT` |
| `habitat.h2`（`id="habitat-title"`） | `The Habitat` |
| `habitat.intro` | `Where Blue Monkey hangs out. Every address and account below is fictional — this character lives only on this page.` |

### 8.1 栖息地条目（`<dl>`，4 条，每条容器 `data-habitat-entry`，纯文本）

| 标签（`<dt>`） | 值（`<dd>`，纯文本，无链接/邮箱/URL） |
|---|---|
| `Canopy HQ` | `Oldest fig tree, Sector 7, The Fictional Jungle` |
| `Handle` | `@bluemonkey — fictional, no real account exists` |
| `Current status` | `Climbing the backlog, one branch at a time (fictional)` |
| `Office hours` | `Whenever the coffee is ready (fictional)` |

**规则**：板块内不得出现任何 `<a>`、`http://`、`https://`、`mailto:`、`tel:`、表单元素或真实社交账号链接。

## 9. Footer 与筋斗云彩蛋（`<footer id="footer">`）

| 键 | 英文定稿 |
|----|----------|
| `footer.copyright` | `© 2026 Blue Monkey / Programmer Wukong. A fictional character showcase. No monkeys were promoted to management.` |
| `cloud.visibleText` | `Somersault Cloud ↑` |
| `cloud.ariaLabel` | `Ride the Somersault Cloud back to top (easter egg)` |
| `cloud.href` | `#home` |
| `cloud.counterPrefix` | `Somersaults: `（可见文本初始 `Somersaults: 0`；`#cloud-count` 初始文本 `0`） |
| `cloud.liveRegion` | `<p id="cloud-quip" role="status" aria-live="polite">` 初始为空字符串 |
| `cloud.quipPersistence` | 台词写入后保留至下一次触发或页面刷新重置，不自动隐藏（无定时清除） |
| `cloud.icon` | 内联 `#px-cloud` 装饰图标（`aria-hidden="true" focusable="false"`） |

### 9.1 台词选择规则（`pickQuip(count)`，纯函数，count 从 1 起）

按顺序命中第一条：

| 条件 | 英文台词 |
|------|----------|
| `count % 72 === 0` | `Seventy-two somersaults! The sky called — it needs a break.` |
| `count % 10 === 0` | `Ten leaps! You have officially traveled farther than this page.` |
| `count % 5 === 0` | `Five somersaults! The clouds are starting to recognize you.` |
| `count === 1` | `10,800 li in one leap!` |
| 其他（按 `idx = (count - 2) % 4` 轮换） | `idx 0`: `Up, up, and back to the top!`；`idx 1`: `Another leap across the clouds!`；`idx 2`: `The wind says hello.`；`idx 3`: `Clouds: slightly ruffled.` |

**示例核对**：`1 → 10,800 li in one leap!`；`2 → Up, up, and back to the top!`；`3 → Another leap across the clouds!`；`4 → The wind says hello.`；`5 → Five somersaults! The clouds are starting to recognize you.`；`6 → Up, up, and back to the top!`（idx = (6-2) % 4 = 0）；`9 → Clouds: slightly ruffled.`（idx = (9-2) % 4 = 3）；`10 → Ten leaps! ...`；`72 → Seventy-two somersaults! ...`。

### 9.2 彩蛋行为契约（与 `contracts/ui-contract.md` §4 一致）

- 有 JS：`click` → 阻止默认跳转 → `count++` → `#cloud-count` 文本 = 十进制 count → `#cloud-quip` 文本 = `pickQuip(count)`（保留至下一次触发或刷新重置，无自动隐藏超时）→ 回顶部（`prefers-reduced-motion: reduce` 时即时，否则平滑）；不写 Cookie/存储、不发请求。
- 无 JS：`href="#home"` 原生回顶；counter 保持 `0`；live region 为空；零报错。
- 键盘：`<a>` 原生 Enter 激活（无需额外 JS 键位）；焦点样式可见。
- 减弱动态效果：即时跳转 + 台词立即出现，无动画。
- 已在顶部/快速连点：计数与台词照常，无布局跳动/错误。
- 刷新/重载：count 重置 `0`，live region 清空。

## 10. 无障碍英文标签（补充）

| 位置 | 英文文本 |
|------|----------|
| Skip link | `Skip to main content` |
| 导航地标 | `aria-label="Primary"` |
| 菜单按钮 | 可见 `Menu`；`aria-label="Toggle navigation menu"`；`aria-expanded` 随开合变化；`aria-controls="primary-nav"` |
| 品牌链接 | `aria-label="Blue Monkey — home"`（仅作为 Home 板块锚点，不承担 back-to-top 语义；返回顶部语义唯一属于筋斗云触发器） |
| Hero 像素头像 | `role="img"` + `aria-label="Pixel-art portrait of Blue Monkey, a fictional blue gorilla programmer"` |
| 装饰元素（eyebrow、图标、分隔图形） | `aria-hidden="true"`；SVG 加 `focusable="false"` |
| 筋斗云触发器 | `aria-label="Ride the Somersault Cloud back to top (easter egg)"` |
| 筋斗云状态区 | `role="status"` `aria-live="polite"` |
| MDPro 推荐块链接 | 可见文本 `Inspect MDPro on GitHub` + `(opens in a new tab)`（可访问名称 `Inspect MDPro on GitHub (opens in a new tab)`）；`href="https://github.com/bluewukong/MDPro"`、`target="_blank"`、`rel="noopener noreferrer"` |
| 外部链接 | **全站仅允许 1 条**：§7.2 MDPro 推荐块链接；其余区域（Works/Habitat/页脚等）不得出现外部链接；**表单/邮箱全站不得出现** |

## 11. 禁用内容（验证脚本断言）

- 旧教程残留：`Trae Solo`、`#intro`、`#setup`、`#basic`、`#advanced`、`#agent`、`#mcp`、`#examples` 均不得出现在 `index.html`。
- 第三方 IP：`King Kong`、`Donkey Kong`、`Black Myth`、`Black Myth: Wukong` 等不得出现。
- 占位文本：`Lorem ipsum`、`[TBD]`、`TODO` 等不得出现（说明性注释除外，实现时直接不写占位）。
- 彩色 Emoji：不得出现任何彩色 Emoji 码点（U+1F000–U+1FAFF、U+2600–U+27BF 等）；`↑`（U+2191）与 `—`（U+2014）、`©`（U+00A9）、`·`（U+00B7）为单色排印符号，允许使用。
- 中文字符：除本文件/内部 SDD 制品外，`index.html`、`style.css`、`app.js`、`favicon.svg`、`README.md` 的用户可见内容不得含 CJK 字符（`README.md` 可保留中文维护说明但要与站点英文界面分离——实现时 `README.md` 建议英文或以英文为主、中文说明区不影响页面检查；验证脚本仅检查站点四个文件与 `index.html` 渲染文本/元数据）。
- 外部链接（CR-001 例外）：`<a href>` 外链全站 MUST 恰好 1 条且只能位于 `[data-mdpro-promo]` 内，`href` 精确为 `https://github.com/bluewukong/MDPro`，`target="_blank"`，`rel` 同时含 `noopener` 与 `noreferrer`；其余 `<a>` MUST 为站内 `#` 锚点；Works/Habitat 子树内 `href` 数为 0；MUST NOT 出现其他 `http://`/`https://`/`mailto:`/`tel:` 外链（canonical/og:url 自引用与 SVG `xmlns` 除外）；站点四个文件中除该链接、canonical/og:url 与 SVG `xmlns` 外无其他 URL；无外域运行时资源请求。

## 12. 审阅检查点（GATE-3 负责人确认项）

- [ ] 角色设定与语气（`Blue Monkey` / `Programmer Wukong` / 虚构声明）
- [ ] Slogan 与 Hero 文案
- [ ] About 三段与 3 个标签
- [ ] Skills 3 类 12 项名称与 1–5 香蕉刻度
- [ ] Works 4 张虚构项目卡（名称/简介/标签/状态）
- [ ] Manifesto 5 条信条 + §7.2 MDPro 推荐块文案（CR-001，GATE-6 补充审阅）
- [ ] Habitat 4 条纯文本条目（无外链）
- [ ] 页脚版权句与筋斗云台词规则

**Version**: 1.1.0 | **Date**: 2026-12-26 | **Status**: CR-001 (MDPro recommendation) integrated; pending GATE-6 owner acceptance
