# Feature Specification: Gorilla Programmer Profile Site

**Feature Branch**: `001-gorilla-programmer-site`

**Created**: 2026-12-26

**Status**: Draft — ⏳ GATE-1 pending human confirmation

**Input**: User description: "把 bluewukong.github.io 改造成介绍一个虚构「大猩猩程序员」角色的单页像素风网站"（立项决策：D1-B 纯虚构 IP / D2-A 整体替换旧教程 / D3-A 像素单页 + 1 个轻量彩蛋 / D4-A 上线 GitHub Pages / D5-C 路人朋友玩梗传播优先 / D6-C 纯英文 / D7 黑白灰 / D8-A 同意立项）

## Clarifications

### Session 2026-12-26

- Q: "Blue Monkey, Programmer Wukong" 与“大猩猩程序员”的设定应如何统一？ → A: Option A — 角色本体是蓝色大猩猩程序员；主称号 **Blue Monkey**，副标题/别名 **Programmer Wukong**；"Monkey" 是角色自嘲式昵称（保留 “gorilla programmer” 核心设定，呼应 `bluewukong` 域名）。
- Q: 黑白灰视觉基调采用深色单色底、浅色单色底，还是同时支持两者切换？ → A: Option A — 仅深色单色底（近黑背景 + 白/灰前景），延续现有暗色像素风，不实现主题切换。
- Q: 页脚那唯一的轻量彩蛋具体采用哪种交互形式？ → A: Option D（孙悟空主题）— **筋斗云（Somersault Cloud）**：页脚单色像素云，激活后以筋斗云方式返回页面顶部并显示俏皮台词（如 "10,800 li in one leap!"），同时充当全站唯一的返回顶部入口；刷新重置，无网络无存储。
- Q: 纯虚构角色 IP 下，Habitat 板块的外部链接具体放哪些？ → A: Option C — 完全无外链：Habitat 全部为虚构纯文本条目，不链接任何真实 URL；Works 卡片同样不使用外部链接（以明确的非链接状态呈现）。
- Q: Slogan、角色故事、技能清单、虚构项目、信条与筋斗云台词等英文文案由谁起草定稿？ → A: Option A — AI 起草全部英文虚构文案并写入 SDD 制品（plan/内容规格附录），负责人在 GATE-3（plan）或 GATE-5 审阅并一次性提出修改。
- Change Request CR-001（负责人，2026-12-26）: 用一个有趣的方式推荐读者去使用 MDPro（https://github.com/bluewukong/MDPro） → A: 在 Manifesto 板块内新增英文趣味推荐块（不新增 section 或导航项）；全站允许且仅允许这 1 条外链（新标签页打开 + `rel="noopener noreferrer"` + 英文无障碍名称提示新标签页）；Works/Habitat 及全站其余区域继续保持零外链，不新增外域运行时请求；宪法同步修订为 v1.1.0（MINOR：仅此 1 条例外）。

## User Scenarios & Testing *(mandatory)*

### User Story 1 - 首访 5 秒认识「Blue Monkey, Programmer Wukong」 (Priority: P1)

作为一名偶然点进 `https://bluewukong.github.io/` 的路人访客，我希望打开首页后立刻知道“这是谁、为什么是蓝色大猩猩程序员/Blue Monkey/Programmer Wukong、有什么好玩的”，从而在几秒内记住这个角色并愿意继续往下看或转发给朋友。

**Why this priority**: 这是站点的存在意义与核心价值（介绍虚构角色 IP）；如果首屏与人物介绍不成立，后续技能/作品/彩蛋都没有意义，因此为 P1，且单独实现即可交付最小价值。

**Independent Test**: 用桌面与移动端分别打开站点根路径，在 5 秒内说出角色主称号 "Blue Monkey"、别名 "Programmer Wukong"、“大猩猩 + 程序员”的设定以及至少 1 个性格标签；仅 Hero + About 两个板块即可完成验证。

**Acceptance Scenarios**:

1. **Given** 访客首次打开根路径且首屏已渲染，**When** 观看首屏，**Then** 首屏展示原创角色主称号 **Blue Monkey**、副标题/别名 **Programmer Wukong**、一句英文 Slogan、黑白灰的角色视觉标识（大猩猩 + 程序员元素）、主行动按钮（引导浏览核心内容）与次行动入口（引导至 Habitat）。
2. **Given** 访客滚动到 About 板块，**When** 阅读内容，**Then** 可读到 2–3 段简短英文介绍，说明角色是谁、为什么是“大猩猩（gorilla）”与“程序员”的结合、以及 "Blue Monkey" 自嘲昵称与 "Programmer Wukong" 别名的由来，并看到恰好 3 个性格标签。
3. **Given** 访客使用 320px 宽的窄屏设备，**When** 首屏渲染，**Then** 标题、Slogan、视觉标识与两个行动入口完整可见，无横向滚动、无遮挡，主要点击目标 ≥ 44×44 逻辑像素。
4. **Given** 角色为纯虚构 IP（D1-B），**When** 访客浏览 Hero 与 About，**Then** 页面不包含真实个人身份信息、不包含第三方已注册角色的名称或借用形象（"Wukong" 仅可取自公有领域古典美猴王典故，不得借用现代版权作品如《黑神话：悟空》的造型或标识），也不包含旧 Trae Solo 教程的任何内容。

---

### User Story 2 - 浏览技能、作品、信条与栖息地 (Priority: P1)

作为一名愿意多停留一会儿的访客，我希望能通过导航快速浏览角色的技能、虚构作品、代码信条与“栖息地/联系”入口，让这个角色从“一个梗”变成有内容、值得转发的完整介绍页。

**Why this priority**: 这是“介绍页”的实质内容（D5-C 受众要求幽默之外仍有 4 成干货）；与 US1 共同构成完整 MVP，且各板块可通过锚点独立验收。

**Independent Test**: 在任意滚动位置通过顶部导航在 1 次点击/轻触内到达 Skills、Works、Manifesto、Habitat，逐项核对数量与内容要求，所有链接可解析，且禁用脚本时内容仍完整可读。

**Acceptance Scenarios**:

1. **Given** 访客位于页面任意位置，**When** 查看顶部导航，**Then** 导航包含品牌标识与不超过 6 个锚点链接（首页/关于/技能/作品/信条/栖息地，对应 6 个核心板块），全部链接指向存在的板块；在手机宽度下折叠为可键盘与辅助技术操作的菜单。
2. **Given** 访客点击/激活任一导航项，**When** 页面滚动结束，**Then** 目标板块标题完整可见且不被固定顶栏遮挡，键盘焦点可见，支持 `prefers-reduced-motion` 时使用即时跳转而非动画。
3. **Given** 访客到达 Skills 板块，**When** 浏览内容，**Then** 至少看到 3 个技能分类、合计不少于 8 项技能，每项技能以黑白灰的趣味等级（如 1–5 级香蕉刻度）表达，等级信息不单靠颜色传达。
4. **Given** 访客到达 Works 板块，**When** 浏览内容，**Then** 看到 3–6 张虚构项目卡片，每张包含项目名、1–2 句英文简介、2–4 个标签，以及明确标注的非链接状态（如 “Coming soon” / “Fictional project — coming soon”）；卡片不指向任何外部 URL，且不存在死链。
5. **Given** 访客到达 Manifesto 板块，**When** 浏览内容，**Then** 看到 3–5 条按编号排列的英文 “Gorilla Coding Laws”，语气幽默且不冒犯。
6. **Given** 访客到达 Habitat 板块，**When** 浏览内容，**Then** 看到完全虚构的栖息地纯文本条目（如虚构地点/虚构称号/虚构账号名 + “fictional” 标注），全板块不包含任何真实可点击外链或 URL；不收集任何个人信息，不含表单。
7. **Given** 浏览器禁用或不支持脚本，**When** 访客打开页面，**Then** 全部 7 个板块内容与锚点导航仍可正常阅读/跳转，浏览器原生锚点行为可用。
8. **Given** 访客到达 Manifesto 板块底部，**When** 浏览 MDPro 推荐块，**Then** 看到英文趣味推荐文案（符合 Blue Monkey 人设且准确描述 MDPro）与清晰按钮链接 `https://github.com/bluewukong/MDPro`；链接以新标签页打开（`target="_blank"` + `rel="noopener noreferrer"`）并在可见文本/无障碍名称中提示 “opens in a new tab”；全站其余区域无可点击外链，该推荐块在无 JS 时仍是普通可用链接。

---

### User Story 3 - 分享链接得体、随时随地上线可达 (Priority: P2)

作为一名想把站点发给朋友的访客/站长，我希望把链接发到聊天或社交平台时能显示清晰的英文标题、摘要与黑白灰图标，并且 `https://bluewukong.github.io/` 已真正可访问、移动端/辅助技术可用。

**Why this priority**: D4-A 明确要求上线；分享预览与可访问性是“玩梗传播优先”（D5-C）的基础设施。依赖 US1/US2 的内容存在，但不改变其内容规格。

**Independent Test**: 本地与线上分别检查页面标题/描述/OG/Twitter 基础元数据与 favicon；线上 URL 返回 HTTPS 200；用键盘、屏幕阅读器与移动端完成核心浏览流程。

**Acceptance Scenarios**:

1. **Given** 访客把根 URL 分享到支持链接预览的平台，**When** 预览抓取页面，**Then** 展示英文标题、英文摘要与黑白灰站点图标/预览信息，不出现旧教程标题。
2. **Given** 站长完成发布配置（公开仓库或启用 Pages），**When** 访客访问 `https://bluewukong.github.io/`，**Then** 通过 HTTPS 返回 HTTP 200 并展示新首页，页面标题与 `h1` 为新站点内容，旧教程标题消失。
3. **Given** 访客仅使用键盘或屏幕阅读器，**When** 浏览完整页面，**Then** 可通过语义地标跳转、按正确标题层级阅读、聚焦所有可交互元素（导航、CTA、彩蛋触发器）并获知状态变化。
4. **Given** 访客使用 320 / 375 / 768 / 1280 / 1440 逻辑像素宽度或 200% 页面缩放，**When** 浏览页面，**Then** 均无横向滚动、无内容截断、导航可用。

---

### User Story 4 - 乘上唯一的筋斗云彩蛋返回顶部 (Priority: P3)

作为一名爱玩梗的访客，我希望在页脚发现并结合孙悟空主题的“筋斗云”彩蛋轻松返回页面顶部，获得一点小惊喜，并乐意把它截图/分享给朋友；同时它不能妨碍正常阅读。

**Why this priority**: 彩蛋是 D3-A 明确保留的趣味亮点，属于锦上添花；不存在彩蛋时核心内容仍然完整，因此为 P3，但实现上必须与主体内容解耦。

**Independent Test**: 在页面滚动到下方后，分别用鼠标、触屏、键盘激活页脚的单色像素筋斗云，确认页面回到顶部并出现俏皮台词与会话内触发次数变化；刷新后状态重置；禁用脚本与开启减弱动态效果时页面依然正常。

**Acceptance Scenarios**:

1. **Given** 页面位于页脚区域的任意滚动位置且存在恰好 1 个彩蛋触发器（单色像素筋斗云），**When** 访客点击或轻触该云朵，**Then** 页面返回到顶部，页脚显示并更新英文俏皮台词（如 "10,800 li in one leap!"；台词保留至下一次触发或页面刷新，不自动隐藏），会话内筋斗次数 +1；全程仅在浏览器本地运行，不发送网络请求、不写入 Cookie/本地存储。
2. **Given** 访客仅使用键盘，**When** 焦点位于筋斗云触发器并按 Enter 或空格，**Then** 触发相同的返回顶部与台词/次数反馈，且变化通过辅助技术可感知的方式播报。
3. **Given** 访客开启了减弱动态效果，**When** 激活筋斗云，**Then** 页面立即跳到顶部、台词即时显示，不播放滚动动画或翻转动效，功能保持可用。
4. **Given** 访客刷新页面或重新打开站点，**When** 再次查看彩蛋，**Then** 会话内筋斗次数恢复初始状态（无持久化），且不收集任何个人数据。
5. **Given** 浏览器禁用脚本，**When** 访客打开页面并激活筋斗云，**Then** 筋斗云作为普通锚点链接将页面带回顶部（原生行为），不报错、不影响任何内容与导航。
6. **Given** 访客已经在页面顶部，**When** 激活筋斗云，**Then** 仍显示台词并将筋斗次数 +1，页面保持稳定、无布局跳动或脚本错误。

---

### Edge Cases

- **脚本禁用/加载失败**：全部 7 个板块文字、导航锚点、链接必须可读可用；折叠菜单需有降级方案（如窄屏直接展示导航或使用原生可用方案）；筋斗云仍作为原生锚点链接可返回顶部。
- **减弱动态效果（prefers-reduced-motion）**：所有动画/平滑滚动/彩蛋动效降级为即时或静态呈现，内容无缺失。
- **窄屏与缩放**：320px 宽度、200% 文本缩放、长项目名/长单词/长 Slogan 换行不溢出；不出现横向滚动条。
- **系统彩色 Emoji 字体**：即使浏览器默认渲染彩色 Emoji，页面最终呈现也必须保持黑白灰；优先使用单色排印/CSS/SVG 像素图形而非彩色 Emoji。
- **唯一外部链接例外（CR-001）**：全站 `<a href>` 外链 MUST 恰好为 1 条——Manifesto 推荐块内指向 `https://github.com/bluewukong/MDPro` 的链接（`target="_blank"`、`rel="noopener noreferrer"`、英文无障碍名称提示新标签页）；Works/Habitat 与其余区域 MUST 保持零外链；页面内全部锚点链接必须指向存在的目标并可解析；分享元数据中如出现站点地址，仅指向本站自身（canonical/og:url）；该外链不得引入外域运行时资源或自动网络请求。
- **筋斗云被快速连续触发 / 在页面顶部触发**：会话内次数/台词有合理上限或稳定处理，不出现布局跳动、文本溢出或脚本错误；已在顶部时仍给出反馈但不滚动异常。
- **高对比度/强制颜色模式**：在 forced-colors 等系统模式下文字与交互控件仍可辨识。
- **未知路径访问**：站点为单页；访问不存在的子路径时允许显示托管平台的默认 404，不要求自定义 404 页（见 Assumptions）。
- **内容缺失**：任何板块都不得保留 Lorem ipsum、占位方括号（如 `[TBD]`）或空板块；未定内容必须在 clarify 阶段确定或采用明确的 “Coming soon” 表达。
- **旧内容残留**：旧教程的标题、导航项、锚点 ID（`#intro` `#setup` `#basic` `#advanced` `#agent` `#mcp` `#examples`）与示例代码均不得残留在新首页。

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**（D2-A）: 根页面 MUST 完全替换现有 “Trae Solo 开发教程”；实现完成后页面上不得残留旧教程的标题、正文、代码示例、章节或旧锚点，旧内容仅保留在 git 历史中。
- **FR-002**（D1-B）: 角色 MUST 为原创虚构 IP，设定为“蓝色大猩猩程序员”，主称号 MUST 为 **Blue Monkey**，副标题/别名 MUST 为 **Programmer Wukong**（"Monkey" 为角色自嘲式昵称，呼应 `bluewukong` 域名）；MUST NOT 使用真实个人身份信息、第三方已注册角色名称或受版权保护的外部角色形象；"Wukong" MUST 仅取自公有领域古典美猴王/孙悟空典故，MUST NOT 借用现代版权作品（如《黑神话：悟空》）的造型、名称组合或标识。
- **FR-003**（D3-A）: 站点 MUST 为单页结构，并按顺序包含 7 个区域：Hero、About、Skills、Works、Manifesto、Habitat、Footer（含彩蛋）。
- **FR-004**: Hero MUST 展示主称号 **Blue Monkey**、副标题/别名 **Programmer Wukong**、一句英文 Slogan、表达“大猩猩 + 程序员”的单色视觉标识、一个指向核心板块的主 CTA、一个指向 Habitat 的次 CTA。
- **FR-005**: About MUST 包含 2–3 段简短英文段落（角色是谁、为何是大猩猩程序员）以及恰好 3 个性格标签。
- **FR-006**: Skills MUST 分为至少 3 个分类、合计不少于 8 项技能；每项技能以黑白灰趣味等级（如 1–5 级）展示，且等级信息不得仅依赖颜色区分。
- **FR-007**: Works MUST 展示 3–6 张虚构项目卡片，每张含项目名、1–2 句英文简介、2–4 个标签，以及明确标注的非链接状态（如 “Coming soon” / “Fictional project — coming soon”）；卡片 MUST NOT 包含任何外部 URL 或可点击外链；MUST NOT 出现死链。
- **FR-008**: Manifesto MUST 展示 3–5 条编号英文 “Gorilla Coding Laws”，风格幽默、非冒犯、无歧视或 NSFW 内容。
- **FR-009**: Habitat MUST 仅展示完全虚构的栖息地/联系纯文本条目（虚构地点、虚构称号/账号名 + “fictional” 标注等）；全板块 MUST NOT 包含任何真实可点击外链、外部 URL、邮箱地址或表单；MUST NOT 收集个人信息。
- **FR-010**: 导航 MUST 含品牌标识与不超过 6 个锚点链接（对应 6 个核心板块）；所有锚点 MUST 指向存在的板块；跳转后目标标题 MUST NOT 被固定顶栏遮挡；移动端菜单 MUST 可键盘与辅助技术操作；品牌链接 MUST 仅作为 Home 板块锚点（无障碍名称使用 home 语义，如 "Blue Monkey — home"），MUST NOT 使用 "back to top" 语义；返回顶部入口 MUST 由页脚唯一的“筋斗云”彩蛋触发器承担（不另设第二个返回顶部控件）。
- **FR-011**（D6-C）: 全部用户可见文案 MUST 为英文，页面语言声明 MUST 标记为英文，包括标题、描述、无障碍标签、替代文本与错误提示；页面渲染文本与元数据中 MUST NOT 出现中文字符；内部 SDD 制品语言不受此限。
- **FR-012**（D7）: 全部渲染视觉 MUST 仅使用黑、白、灰（无彩色相/无彩色点缀、无彩色 Emoji），并采用**深色单色底**（近黑背景 + 白/灰前景），不提供浅色主题或主题切换；MUST 延续可检查的像素风基线（整数网格硬边像素图形、直角/硬边边框、等宽字体、无平滑渐变或模糊阴影）；文本与背景对比度要求统一见 FR-014。
- **FR-013**: 站点 MUST 在 320px–1440px+ 宽度范围可用；在 320/375/768/1280/1440 逻辑像素宽度下无横向滚动与内容截断；可交互目标 MUST ≥ 44×44 逻辑像素。
- **FR-014**: 页面 MUST 使用语义化地标、唯一主标题与有序标题层级；键盘焦点 MUST 可见；导航、CTA、彩蛋 MUST 可键盘操作；MUST 尊重用户“减弱动态效果”的系统偏好；MUST 提供跳过导航直达主内容的快捷方式；正文对比度 ≥ 4.5:1、大号文字 ≥ 3:1（WCAG AA）。
- **FR-015**: 站点 MUST 包含恰好 1 个轻量彩蛋——页脚的孙悟空主题“筋斗云”（Somersault Cloud，单色像素云朵）；激活后 MUST 将页面返回顶部、显示并更新英文俏皮台词（如 "10,800 li in one leap!"；台词保留至下一次触发或页面刷新，不自动隐藏）并将会话内筋斗次数 +1；MUST 支持鼠标、触屏、键盘（Enter/空格）触发并向辅助技术播报台词与次数变化；无脚本时 MUST 作为原生锚点链接返回顶部；状态仅存于当前会话、刷新重置；MUST NOT 发起网络请求、写入 Cookie/本地存储或采集数据；减弱动态效果下 MUST 立即跳转并显示静态台词；在页面顶部触发时 MUST 仍给出反馈且页面稳定；触发器 MUST 具有可被辅助技术识别的英文名称并体现彩蛋/返回顶部用途。
- **FR-016**: 页面 MUST 提供唯一英文标题、英文 meta description、基础 Open Graph / Twitter Card 元数据与黑白灰 favicon；分享预览 MUST NOT 出现旧教程标题。
- **FR-017**: 在脚本禁用时，全部板块内容与锚点导航 MUST 仍然可读可用；所有交互 MUST 为渐进增强。
- **FR-018**: 站点 MUST 为纯静态、无后端、无登录、无追踪分析；核心内容 MUST NOT 依赖第三方脚本、外部字体或 CDN；核心页面资源（页面文档、样式、脚本与站点图标）未压缩总量 MUST ≤ 307,200 bytes（300 KiB）。
- **FR-019**（D4-A）: 站点 MUST 可发布到 GitHub Pages 的 `https://bluewukong.github.io/`（HTTPS 返回 HTTP 200 并展示新首页）；仓库公开/Pages 开关等平台设置由项目负责人完成。
- **FR-020**: `README.md` MUST 更新为新站点说明（虚构角色定位、本地预览方式、目录与发布说明），以便后续维护。
- **FR-021**: 交付时所有板块 MUST 为完整定稿英文文案，MUST NOT 含 Lorem ipsum、`[TBD]` 等占位内容；未完成的虚构条目以明确的 “Coming soon” 状态呈现。
- **FR-022**: 全部英文虚构文案（Slogan、About 故事、≥3 类 ≥8 项技能、3–6 个虚构项目、3–5 条信条、筋斗云台词、Habitat 条目）MUST 在 `speckit.plan` 阶段形成可追溯的内容规格并纳入 SDD 制品；负责人 MUST 在 GATE-3 或 GATE-5 审阅；实现结果 MUST 与审定文案一致，任何文案增删改 MUST 先回写内容规格与 spec 相关条目。
- **FR-023**（Owner Change Request CR-001，2026-12-26）: 站点 MUST 在 `#manifesto` 板块内提供一个英文趣味 MDPro 推荐块（不新增 `<section>` 或导航项），推荐读者使用 MDPro，并包含全站唯一的 `<a href="https://github.com/bluewukong/MDPro" target="_blank" rel="noopener noreferrer">` 链接；链接可见文本与无障碍名称 MUST 为英文并提示 “opens in a new tab”；文案 MUST 幽默、符合 Blue Monkey 人设、准确描述 MDPro（Markdown 只读阅读器，不虚构功能）；全站其余 `<a>` MUST 为站内锚点且 Works/Habitat 等区域保持零外链；点击该链接前 MUST NOT 产生任何外域请求；该推荐块在无 JS 时 MUST 保持可用；该外链为全站唯一允许的例外。

### Key Entities

> 站点无持久化数据、无用户账户、不采集个人信息；以下为内容实体。

- **Character Persona（角色设定）**: 虚构角色的主称号（**Blue Monkey**）、副标题/别名（**Programmer Wukong**）、物种设定（蓝色大猩猩程序员）、Slogan、身份设定、3 个性格标签、视觉标识描述；为全站内容的一致性来源。术语规范：主称号统一用 "Blue Monkey"，别名统一用 "Programmer Wukong"，物种统一称 "gorilla"（"Monkey" 仅作为角色自嘲昵称出现）。
- **Section（板块）**: 6 个核心板块 + 页脚；具有标题、锚点标识、顺序与内容归属。
- **Skill Item（技能项）**: 名称、所属分类（≥3 类）、趣味等级（1–5 级）、可选趣味备注。
- **Project Card（虚构项目卡）**: 项目名、简介（1–2 句）、标签（2–4 个）、非链接状态标注（如 “Coming soon” / “Fictional project — coming soon”）；无外部链接。
- **Manifesto Law（信条条目）**: 编号、英文短句（3–5 条）。
- **Habitat Entry（栖息地条目）**: 纯文本展示名 + 虚构描述（如 fictional habitat/status），无目标链接、无真实 URL。
- **MDPro Promo（推荐块）**: 位于 Manifesto 板块内的英文趣味推荐块；字段：eyebrow、heading（h3）、body 文案、链接可见文本 + 新标签页提示、固定 URL `https://github.com/bluewukong/MDPro`、`target="_blank"`、`rel="noopener noreferrer"`；为全站唯一外部链接。
- **Easter Egg State（筋斗云瞬时状态）**: 当前会话内的筋斗触发次数与最近一句台词状态，仅驻留运行内存，刷新重置；不持久化、不联网。
- **Share Metadata（分享元数据）**: 英文标题、英文摘要、分享图信息、favicon。

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 5 名首次访问者中至少 4 名（≥80%）在无提示观看根页面 5 秒后，能说出站点介绍的是虚构的“大猩猩程序员”，并回忆起角色主称号 "Blue Monkey"（或别名 "Programmer Wukong"）与至少 1 个性格特点。
- **SC-002**: 6 个核心板块 100% 可从顶部导航在 ≤1 次点击/轻触内到达；页面内 100% 锚点与站内链接均可解析，死链数为 0；外部 `<a href>` 外链数 MUST 恰好为 1（仅 `https://github.com/bluewukong/MDPro`，`target="_blank"` + `rel="noopener noreferrer"`），其余外链数为 0。
- **SC-003**: 页面渲染文本与分享元数据中 100% 为用户可见英文，中文字符出现次数为 0。
- **SC-004**: 源码与内联样式/图形中的颜色值 100% 为黑白灰（R=G=B，由自动化静态检查验证）；渲染画面无任何彩色相或彩色 Emoji（由人工截图/取色抽查并按 quickstart §4.8 记录验收）。
- **SC-005**: 在 320、375、768、1280、1440 逻辑像素五档视口下，横向滚动与内容截断发生次数均为 0；可交互目标 100% ≥ 44×44 逻辑像素。
- **SC-006**: 自动化可访问性审计的严重与致命违规数为 0；仅用键盘可完成全部核心流程（跳过导航、菜单、导航、CTA、彩蛋）；正文对比度达到 WCAG AA。
- **SC-007**: 本地预览服务下，自动化页面质量审计的 Performance、Accessibility、Best Practices、SEO 四项得分在移动端与桌面端模拟中均 ≥ 90。
- **SC-008**: 核心页面资源未压缩总量 ≤ 307,200 bytes（300 KiB）；加载核心内容、字体与脚本所需的外部域名请求数为 0。
- **SC-009**: 关闭脚本时，7 个区域内容 100% 可读、全部锚点链接可用；脚本启用时浏览器控制台错误数为 0。
- **SC-010**: 告知 5 名非正式测试者“页面里藏了一个彩蛋”后，至少 3 名（≥60%）能在 2 分钟内发现并触发页脚筋斗云；从已向下滚动的状态触发后页面回到顶部并出现英文俏皮台词、会话内次数 +1；触发仅更新本地瞬时状态、刷新后重置，且网络请求与存储写入次数均为 0。
- **SC-011**: 发布完成条件下，`https://bluewukong.github.io/` 通过 HTTPS 返回 HTTP 200，页面标题与 `h1` 为新站点内容，旧教程标题出现次数为 0（若负责人暂未完成平台设置，本项标记为 blocked 而非通过）。
- **SC-012**: 维护者在按 README 说明操作时，可在 ≤10 分钟内完成“修改/新增 1 张虚构项目卡片并在本地预览验证”，且无需安装额外构建工具链。
- **SC-013**: Manifesto 板块内可见英文趣味 MDPro 推荐块（含标题、文案、按钮式链接）；全站外部 `<a>` 外链数恰好为 1 且指向 `https://github.com/bluewukong/MDPro`（新标签页 + `rel="noopener noreferrer"` + 新标签页提示）；该链接点击前不产生任何外域网络请求；其余区域外链数为 0。

## Assumptions

- **决策基线**（2026-12-26 负责人确认）：D1-B 纯虚构角色 IP、D2-A 整体替换旧教程、D3-A 像素风单页 + 1 个轻量彩蛋、D4-A 上线 GitHub Pages、D5-C 受众以路人/朋友/玩梗传播为先（幽默 6 : 干货 4）、D6-C 纯英文界面、D7 黑白灰配色、D8-A 同意立项。
- **角色命名与文案**：角色命名已确认（Clarifications Session 2026-12-26）——主称号 **Blue Monkey**、副标题/别名 **Programmer Wukong**，角色本体为蓝色大猩猩程序员，"Monkey" 为自嘲式昵称。英文虚构文案（Slogan、About 故事、技能清单、虚构项目、信条、筋斗云台词、Habitat 条目）由 AI 起草并写入 plan 阶段的内容规格，负责人在 GATE-3 或 GATE-5 审阅定稿（Clarifications Session 2026-12-26，Option A）；不得使用 King Kong、Donkey Kong 等第三方已注册角色名，也不得借用现代版权作品的悟空造型。
- **虚构边界**：D1-B 意味着不需要真实姓名、真实邮箱或真实履历；Habitat 已确认（Clarifications Session 2026-12-26）为完全无外链的虚构纯文本条目，Works 卡片同样不使用外部链接；不收集访客任何数据；全站唯一允许的外部 URL 外链为 CR-001 的 MDPro 推荐链接（位于 Manifesto 推荐块，见 FR-023），其余区域不包含外部 URL 外链。
- **MDPro 推荐边界（CR-001）**：MDPro（`https://github.com/bluewukong/MDPro`）是负责人指定的真实开源 Markdown 只读阅读器项目；推荐块为全站唯一真实产品引用与唯一外链，不虚构其功能、不引入其脚本/样式/图标等外部运行时资源、不新增表单/追踪/自动请求。
- **视觉基调**：D7 黑白灰已确认（Clarifications Session 2026-12-26）采用**仅深色单色底**（近黑背景 + 白/灰前景），延续现有暗色像素风基因，不实现浅色主题或主题切换；不使用彩色 Emoji，角色与香蕉元素用单色排印/CSS/SVG 像素图形表达。角色名中的 "Blue" 只是名称文本，视觉配色仍 MUST 严格限定为黑、白、灰（FR-012），不得因名称引入蓝色。
- **彩蛋形式（已确认）**：1 个页脚孙悟空主题“筋斗云（Somersault Cloud）”彩蛋兼返回顶部入口（点击/轻触/键盘触发后返回顶部，显示如 "10,800 li in one leap!" 的英文俏皮台词，会话内筋斗次数 +1，无持久化、无网络、刷新重置；无脚本时为原生锚点链接；减弱动态效果下立即跳转）；全站不再包含其他彩蛋。
- **内容去留**：现有 Trae Solo 教程被整体替换，旧内容仅保留在 git 历史中，不做 `/legacy/` 在线归档页。
- **范围边界**：首期不做博客、多页、后端、表单、评论、登录、分析埋点、多语言切换、深浅主题切换、自定义 404 页面、自定义域名、小游戏（保留后续演进可能，但不在本期规格内）。
- **平台与发布**：GitHub Pages 用户站点；负责人负责将仓库设为公开（或确认所用套餐支持私有 Pages）并在 Settings → Pages 启用 `main` 分支根目录发布；HTTPS 使用平台默认能力。若负责人暂未执行平台设置，本地验收照常完成，仅 SC-011 记为 blocked。
- **浏览器支持**：主流现代浏览器最近两个大版本（Chrome、Edge、Firefox、Safari 桌面与移动版）；不要求支持 Internet Explorer。
- **资产与依赖**：不使用外部图片、外部字体、图标库或第三方运行时库；使用系统等宽字体栈与自绘 CSS/SVG 单色像素图形；仓库保持零构建或仅可选使用本地校验工具。
- **文档与制品**：站点所有用户可见文案为英文；`.specify/` 下 SDD 制品与 `README.md` 可继续使用中文/英文混排以便负责人阅读。
- **质量门**：本规格在进入 `speckit.plan` 前必须经过 `speckit.clarify` 与人工确认（GATE-1/GATE-2）；任何 clarify/analyze 发现的歧义、冲突或遗漏必须回写本 spec 或 plan 后再推进。

## Out of Scope

- 后端服务、数据库、留言/表单、登录注册、支付、广告、第三方统计或埋点。
- 真实个人履历/联系方式披露、真实人物 impersonation。
- 多页站点、博客/CMS、评论系统、在线归档旧教程页面。
- 彩色视觉、彩色 Emoji、自定义域名、多语言切换、深浅主题切换。
- 互动小游戏、终端命令模式、超出单个彩蛋的复杂交互。
- 自定义 404 页面、站内搜索、离线 PWA 能力。
