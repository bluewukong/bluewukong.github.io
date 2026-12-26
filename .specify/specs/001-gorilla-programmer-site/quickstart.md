# Quickstart Validation Guide — 001-gorilla-programmer-site

**Date**: 2026-12-26
**目的**：以可重复的命令与手工场景，端到端验证 `spec.md` 的 FR-001 ~ FR-023 与 SC-001 ~ SC-013，覆盖 `quickstart` 的前置条件、本地预览、自动检查、浏览器审计与线上发布验收。详细契约见 `contracts/ui-contract.md`，文案基准见 `content-spec.md`。
**约束**：本指南不包含完整实现代码；实现细节属于 `tasks.md` 与 `speckit.implement` 阶段。

---

## 1. 前置条件

| 项 | 要求 | 检查命令 |
|----|------|----------|
| Python | 3.10+（仅用于本地静态服务器与验证脚本，标准库即可） | `python --version` |
| 浏览器 | Chrome / Edge 最新两个大版本（Firefox/Safari 可选交叉验证） | 手动打开 |
| 工作目录 | 仓库根目录（含 `index.html`、`style.css`、`app.js`、`favicon.svg`） | `Get-Location` / `pwd` |
| 网络 | 本地验收全程不需要外网；线上验收（SC-011）需要 | — |
| 可选工具 | Chrome/Edge DevTools（Lighthouse 与 Rendering 面板）；无需 npm 安装任何包 | F12 |

---

## 2. 启动本地预览

```powershell
# 仓库根目录
python -m http.server 8000
```

浏览器打开：`http://localhost:8000/`

- 预期：HTTP 200，显示新首页（英文标题 `Blue Monkey — Programmer Wukong`），不是旧 Trae Solo 教程。
- 验证脚本（实现后存在）：

```powershell
python scripts/verify-site.py
# 预期：打印各项 PASS 摘要并退出码 0；任何 FAIL 退出码 1
```

> 说明：`scripts/verify-site.py` 为静态检查（结构、锚点、外链、语言、灰度、体积、数量钩子、禁用词、元数据、彩蛋初始状态），不替代浏览器手工/审计场景。

---

## 3. 自动检查验收（SC-002 ~ SC-004、SC-008、SC-009 部分）

| 场景 | 操作 | 期望结果 | 对应 |
|------|------|----------|------|
| V1 结构/锚点 | `python scripts/verify-site.py` | 0 FAIL；ID 唯一、6 导航锚点全部可解析、单 `h1`、地标齐全、skip link 存在 | SC-002 |
| V2 外链唯一例外（CR-001） | 同上 | `<a href>` 外链数恰好 1（仅 Manifesto `[data-mdpro-promo]` 内 `https://github.com/bluewukong/MDPro`，`target="_blank"`、`rel` 含 `noopener`+`noreferrer`、英文名称含新标签页提示）；其余 `<a>` 均为站内锚点；无表单/邮箱/`mailto:`/`tel:`、Habitat/Works 无链接；`index.html` 的 `http(s)://` 仅 3 处（canonical、og:url、MDPro 链接）+ `favicon.svg` 仅 SVG `xmlns` | SC-002、SC-013、FR-009、FR-023 |
| V3 语言 | 同上 | `lang="en"`；渲染文本与 meta 中 CJK 字符 = 0；禁用词逐项为 0（`Trae Solo`、旧锚点 `id="intro"`/`id="setup"`/`id="basic"`/`id="advanced"`/`id="agent"`/`id="mcp"`/`id="examples"`、`King Kong`、`Donkey Kong`、`Black Myth`、`Lorem ipsum`、`[TBD]`、`TODO`） | SC-003、FR-011、FR-021、FR-002 |
| V4 灰度（静态部分） | 同上 | `style.css`、内联 SVG/属性颜色全部 R=G=B；无彩色 Emoji 码点（SC-004 渲染部分在 §4.8 人工抽查记录） | SC-004、FR-012 |
| V5 内容数量 | 同上 | `[data-persona-tag]`=3、`[data-skill-category]`≥3、`[data-skill-item]`≥8（tier 1..5 且含 `N / 5 bananas`）、`[data-project-card]` 3–6（无链接）、`[data-law]` 3–5、`[data-habitat-entry]`=4 | FR-005~FR-009 |
| V6 体积/请求 | 同上 + DevTools Network（Hard reload, Disabled cache） | 四核心文件未压缩和 ≤ 307,200 bytes（300 KiB）；Network 中除本地四文件（index/style/app/favicon）外无任何请求；控制台 0 错误 | SC-008、SC-009 |
| V7 元数据 | 同上 | title/description/OG/Twitter/canonical/theme-color/favicon 齐全英文；description ≤160 字符；无 `og:image` 外链 | FR-016 |
| V8 彩蛋初始态 | 同上 | `#cloud-egg[href="#home"]` 存在且唯一、`aria-label` 英文正确；`#cloud-count` 初始 `0`；`#cloud-quip` 为空且有 `role="status"`/`aria-live="polite"` | FR-015 |
| V9 旧内容与占位清除 | 同上 | 站点四个文件（`index.html`/`style.css`/`app.js`/`favicon.svg`）中 `Trae Solo`、`King Kong`、`Donkey Kong`、`Black Myth`、`Lorem ipsum`、`[TBD]`、`TODO` 及旧锚点 `id="intro"`/`id="setup"`/`id="basic"`/`id="advanced"`/`id="agent"`/`id="mcp"`/`id="examples"` 出现次数均为 0 | FR-001、FR-002、FR-021 |

---

## 4. 手工交互验收（US1 ~ US4、SC-001、SC-010）

在 `http://localhost:8000/` 执行，桌面与移动视口各跑一遍主要流程。

### 4.1 首访 5 秒测试（US1 / SC-001）

1. 请 5 名未见过页面的测试者打开根路径，观看 5 秒后移开视线。
2. 提问：“这个网站介绍的是谁？他的名字是什么？你记得他有什么特点？”
3. **通过**：≥80%（5 人中至少 4 人）能说出虚构的 gorilla programmer、`Blue Monkey`（或 `Programmer Wukong`）以及至少 1 个性格/特点。
4. 检查首屏可见：主称号、别名、Slogan、像素大猩猩头像、两个 CTA、4 条 quick facts。

### 4.2 内容浏览（US2）

1. 从页面任意位置点击每个导航项（Home/About/Skills/Works/Manifesto/Habitat）：均 1 次点击到达，目标 `<h2>`/`<h1>` 不被 sticky 顶栏遮挡。
2. 核对 About：2–3 段英文 + 恰好 3 个全大写标签；存在 “fictional” 声明。
3. 核对 Skills：3 个分类、12 个技能项；每项有 5 个香蕉图标 + 可见文本 `N / 5 bananas`；核对 3 个 5 分项、5 个 4 分项、4 个 3 分项（见 content-spec §5）。
4. 核对 Works：4 张卡片、每张 3 个标签、状态 `Fictional — coming soon` 为纯文本，无任何可点击链接。
5. 核对 Manifesto：5 条编号信条，文本与 `content-spec.md` §7 一致。
6. 核对 Habitat：4 条纯文本条目，无链接/邮箱/表单；文本含 `fictional` 标注。
7. 核对 Manifesto 底部 MDPro 推荐块（CR-001）：可见英文趣味标题 `Even a Gorilla Has to Read the Docs`、正文与按钮式链接 `Inspect MDPro on GitHub (opens in a new tab)`；链接指向 `https://github.com/bluewukong/MDPro`，鼠标中键/点击在新标签页打开（`target="_blank"` + `rel="noopener noreferrer"`）；DevTools Network 在点击前无任何外域请求；全站其余区域无外链。

### 4.3 筋斗云彩蛋（US4 / SC-010）

| 步骤 | 操作 | 期望 |
|------|------|------|
| E1 鼠标/触屏 | 滚动到页脚，点击/轻触 `Somersault Cloud ↑` | 页面回到顶部；`Somersaults: 1`；`#cloud-quip` 显示 `10,800 li in one leap!` |
| E2 键盘 | 刷新后在页脚用 Tab 聚焦云朵，按 Enter | 焦点样式可见；触发与 E1 相同；屏幕阅读器/Chrome Accessibility 树可见 live region 文本 |
| E3 连击 | 快速点击 4 次（count 变 2,3,4,5） | 依次显示 `Up, up, and back to the top!`、`Another leap across the clouds!`、`The wind says hello.`、`Five somersaults! The clouds are starting to recognize you.`；无布局跳动/报错 |
| E4 顶部触发 | 在页面顶部再次激活云朵 | 计数 +1、台词更新，页面稳定不抖动 |
| E5 刷新重置 | F5 刷新 | 计数回到 `0`，台词区清空；DevTools Application 中无 Cookie/localStorage/sessionStorage 写入；Network 无新增请求 |
| E6 减弱动态效果 | DevTools Rendering → Emulate CSS media feature `prefers-reduced-motion: reduce`，滚动到页脚再激活 | 页面立即跳到顶部（无平滑滚动动画），台词即时出现 |
| E7 禁用 JS | DevTools Settings/Commands 禁用 JavaScript 后刷新，点击云朵 | 作为原生锚点跳回顶部；计数保持 `0`；页面其余内容与导航正常；控制台无错误 |
| E8 可发现性 | 告知 5 名非正式测试者“页面里藏了一个彩蛋”，2 分钟内自由探索 | ≥3/5（≥60%）成功发现并触发页脚筋斗云 |

> 台词持久性：E1–E4 中 `#cloud-quip` 的台词保留至下一次触发或刷新（无自动隐藏超时）；刷新后（E5）计数归 0 且台词区清空。

### 4.4 无 JS 完整阅读（FR-017 / SC-009）

1. 禁用 JavaScript 刷新页面。
2. **通过**：7 个区域全部文本可读；全部导航链接/CTA/云朵锚点可用（原生行为）；移动端导航默认展开可见；无空白区块或错误。

### 4.5 键盘与辅助技术（FR-014 / SC-006 手工部分）

1. 仅用键盘：`Tab` 首焦点为 Skip link → `Enter` 跳至 `#main-content`；继续 `Tab` 依次经过品牌、菜单按钮（移动视口）、6 个导航、Hero 2 CTA、云朵；焦点始终可见。
2. 移动视口（375px）：`Tab` 到 `Menu` 按钮 → `Enter` 展开（`aria-expanded="true"`）→ `Tab` 进菜单链接 → `Escape` 关闭且焦点回到按钮。
3. Chrome DevTools Accessibility/屏幕阅读器（NVDA/VoiceOver 任一可用时）：地标列表含 header/main/nav/footer；标题层级为单个 h1 → 5 个 h2（About/Skills/Works/Manifesto/Habitat）→ h3（Skills 分类与 Works 项目名）；云朵触发后 live region 文本被朗读/可见。
4. 对比度抽查：正文/导航/按钮/弱化文本颜色使用 `research.md` D-02 令牌（均 ≥7:1）；可用 DevTools 取色计算。

### 4.6 响应式与缩放（FR-013 / SC-005）

在 DevTools 设备栏分别设置宽度 `320`、`375`、`768`、`1280`、`1440` 逻辑像素：

- **通过**：无横向滚动条（`document.documentElement.scrollWidth <= window.innerWidth`）；无文字/卡片被截断；导航/菜单在 320–375 折叠为菜单按钮，≥768 横向展示；所有可交互目标渲染尺寸 ≥44×44。
- 页面缩放 200%（Ctrl+ 或 DevTools 文本缩放）：内容不重叠、不溢出；长项目名/长单词换行正常。

### 4.7 浏览器审计（SC-006 / SC-007）

1. Chrome DevTools → Lighthouse：模式 Navigation，设备分别选 Mobile 与 Desktop，勾选全部四类（Performance / Accessibility / Best Practices / SEO），在本地 `http://localhost:8000/` 运行。
2. **通过**：两项设备模拟中四类得分均 ≥90；Accessibility 中 critical/serious 违规 = 0；Console Errors = 0。
3. 如可用 axe DevTools 扩展：额外扫描，critical/serious = 0。
4. 将报告导出或截图存档（建议命名：`lighthouse-mobile-<date>.html`、`lighthouse-desktop-<date>.html`），并在验收记录中写明分数。

### 4.8 视觉与分享预览抽查

- 全页面截图/取色（SC-004 渲染部分）：仅深色单色底 + 黑/白/灰；无任何彩色像素或彩色 Emoji（包括技能香蕉图标、头像、云朵）；验证脚本 V4 仅覆盖静态颜色值，渲染层由本项人工抽查并记录。
- 像素风基线（`contracts/ui-contract.md` §6）：像素 SVG 为整数网格 `<rect>` + `shape-rendering="crispEdges"`；面板/按钮/徽章为直角或硬边边框（无圆角）；仅硬边偏移阴影（如 `4px 4px 0`），无模糊阴影/平滑渐变；标题与 UI 为系统等宽字体栈；favicon 为 16×16 像素网格 crispEdges。
- 查看页面源代码 `<head>`：title/description/OG/Twitter 文本为英文且与 content-spec §2 一致；favicon 显示为黑白灰像素大猩猩头。
- 本地不易验证社交平台抓取时，以 `<head>` 元数据逐项核对替代，并在验收记录注明。

---

## 5. 线上发布验收（D4-A / FR-019 / SC-011，负责人完成平台设置后）

前置：负责人已将仓库设为公开（或确认套餐支持私有 Pages）并在 GitHub Settings → Pages 启用 `Deploy from a branch` → `main` → `/ (root)`。

```powershell
# 1) HTTP 状态与 HTTPS（PowerShell 7+ / curl.exe 均可）
curl.exe -I https://bluewukong.github.io/
# 预期：HTTP/2 200；或 HTTP/1.1 200 OK；无重定向循环

# 2) 抓取首页内容做标题与旧内容检查（PowerShell）
$html = (Invoke-WebRequest -Uri "https://bluewukong.github.io/" -UseBasicParsing).Content
$html -match "<title>Blue Monkey"
$html -match "Trae Solo"   # 预期 False
$html -match "Programmer Wukong"  # 预期 True
```

| 检查 | 期望 |
|------|------|
| 状态/协议 | `https://bluewukong.github.io/` 返回 HTTP 200（HTTPS 有效） |
| 页面内容 | `<title>` 与 `<h1>` 为新站内容（`Blue Monkey — Programmer Wukong \| Gorilla Programmer` / `Blue Monkey`）；`Trae Solo` 与旧锚点出现 0 次 |
| 资源 | 线上加载的 CSS/JS/favicon 来自本站自身；无外部请求 |
| 若平台设置未完成 | 记录 SC-011 = **blocked**（注明原因：仓库可见性/Pages 未启用），其余验收照常判定；不将 blocked 记为通过 |

---

## 6. 验收记录模板（Implement / GATE-6 使用）

```markdown
## 验收记录 — 2026-12-26
- [ ] V1~V9 verify-site.py 结果：__/9 PASS（附加输出摘要）
- [ ] SC-001 首访测试（n=5）：__/5 通过
- [ ] SC-005 视口 320/375/768/1280/1440：通过/失败备注
- [ ] SC-006 键盘/AT + 自动扫描 0 critical/serious
- [ ] SC-007 Lighthouse Mobile: P__ A__ BP__ SEO__；Desktop: P__ A__ BP__ SEO__
- [ ] SC-008 资源体积：__ bytes（≤307,200 bytes / 300 KiB）；外域请求 0
- [ ] SC-009 无 JS 验收通过；Console 错误 0
- [ ] SC-010 彩蛋 E1~E8 通过（发现率 __/5）
- [ ] SC-012 维护者改卡片计时：__ 分钟（≤10）
- [ ] SC-013 MDPro 推荐块可见、唯一外链 URL/target/rel/新标签提示正确、点击前外域请求 0
- [ ] SC-011 线上：200/标题通过；或 blocked（原因：____）
```

---

## 7. 故障排查（常见）

| 现象 | 排查 |
|------|------|
| 打开 `localhost:8000` 仍是旧教程 | 确认运行目录为仓库根且 `index.html` 已被新实现替换；硬刷新（Ctrl+F5）清缓存 |
| `verify-site.py` 报锚点不存在 | 检查导航/CTA/云朵 `href="#..."` 与目标 ID 拼写完全一致（大小写敏感） |
| 灰度检查失败 | 检查是否误用了 `#0d1117` 等偏色值、彩色 Emoji、SVG 默认黑之外的颜色；统一改回 `style.css` `:root` 灰度令牌 |
| Lighthouse Accessibility 掉分 | 常见：对比度不足（不要用 `#737373` 当正文）、缺 `aria-label`、按钮目标 <44px、标题层级跳级、图标未 `aria-hidden` |
| 无 JS 时菜单不可用 | 确认菜单按钮在无 JS 时 `hidden`，且 `.nav-list` 默认样式可见；折叠样式仅在 `html.js` 下生效 |
| 无 JS 时云朵无效 | 确认 `#cloud-egg` 是 `<a href="#home">` 而非 `<button>`；`#home` 目标存在 |

**Version**: 1.0.0 | **Date**: 2026-12-26
