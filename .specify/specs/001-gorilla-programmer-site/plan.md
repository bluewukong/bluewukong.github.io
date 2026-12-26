# Implementation Plan: Blue Monkey — Programmer Wukong Profile Site

**Branch**: `001-gorilla-programmer-site` | **Date**: 2026-12-26 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `.specify/specs/001-gorilla-programmer-site/spec.md`（及 `content-spec.md`、`clarify-report.md`、`.specify/memory/constitution.md` v1.0.0）

**Status**: Draft — ⏳ GATE-3 pending human confirmation

## Summary

将 `bluewukong.github.io` 从「Trae Solo 开发教程」整体替换为介绍原创虚构角色 **Blue Monkey（别名 Programmer Wukong）** 的纯静态单页像素风网站：严格黑白灰深色单色底、纯英文、幽默玩梗优先（幽默 6 : 干货 4）、除 CR-001 唯一 MDPro 推荐外链外无外链/表单/追踪、无 JS 可读可导航、320–1440+ 响应式与 WCAG AA 无障碍、唯一彩蛋为页脚孙悟空主题“筋斗云（Somersault Cloud）”（返回顶部 + 俏皮台词 + 会话内计数），并在 Manifesto 内提供趣味 MDPro 推荐块（CR-001）。技术路线为 HTML5 + 单 `style.css` + 极简原生 `app.js` + 内联单色 SVG 像素图形 + `favicon.svg`，零构建、零运行时依赖，直接由 GitHub Pages `main` 根目录发布。

## Technical Context

**Language/Version**: HTML5、CSS3（自定义属性/Grid/Flexbox/媒体查询）、原生 JavaScript（ES2017+，无模块打包）；可选 Python 3.10+（仅开发期本地静态服务器与标准库验证脚本，非站点运行时）

**Primary Dependencies**: 无运行时依赖（无框架、无库、无外链字体/图标/CDN）；开发期仅复用浏览器 DevTools（Lighthouse/axe 可选）与 Python 标准库

**Storage**: 无（不写 Cookie / localStorage / sessionStorage / IndexedDB）；筋斗云计数仅存于页面 JS 内存变量，刷新重置

**Testing**: `scripts/verify-site.py`（Python 标准库静态校验，覆盖结构/锚点/唯一外链例外/语言/灰度/体积/数量钩子/禁用词/元数据/MDPro 推荐块/彩蛋初始态）+ `quickstart.md` 手工与浏览器审计（键盘、无 JS、reduced-motion、五档视口、Lighthouse Mobile/Desktop 四项 ≥90）

**Target Platform**: GitHub Pages 用户站点 `https://bluewukong.github.io/`（HTTPS，`main` 分支根目录，`.nojekyll`）；现代浏览器最近两个大版本（Chrome/Edge/Firefox/Safari 桌面与移动版），不要求 IE

**Project Type**: 单页静态网站（single project，直接部署仓库根目录）

**Performance Goals**: 核心资源（`index.html` + `style.css` + `app.js` + `favicon.svg`）未压缩总量 ≤ 307,200 bytes（300 KiB）；0 外部运行时请求；Lighthouse/equivalent Performance、Accessibility、Best Practices、SEO 移动端与桌面端模拟均 ≥ 90；浏览器控制台 0 错误

**Constraints**: 严格灰度（仅黑/白/灰 R=G=B，深色单色底，无主题切换、无彩色 Emoji）；用户可见文案与元数据纯英文；原创虚构 IP（不得含真实个人信息、第三方注册角色名/现代版权悟空造型）；全站外链恰好 1 条（仅 CR-001 Manifesto 内 MDPro 推荐链接，新标签页+安全 rel），其余 0 外链/0 表单/0 邮箱/0 追踪，0 外域运行时资源请求；无后端/博客/多页/登录/搜索/自定义 404/自定义域名；`prefers-reduced-motion`、forced-colors、200% 缩放、≥44×44 目标、跳过链接、键盘全流程可用；GitHub 仓库公开/Pages 开关由负责人操作（未完成时 SC-011 记 blocked）

**Scale/Scope**: 1 个页面、7 个区域（6 个核心 `<section>` + `<footer>`）、6 个导航锚点、3 类 12 项技能、4 张虚构项目卡、5 条信条、4 条栖息地纯文本、1 个轻量彩蛋（筋斗云）、约 6 个交付文件

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| 宪法原则/条款 | 计划对应设计 | 判定 |
|---------------|--------------|------|
| **I. Static-First & Zero-Build Delivery (NON-NEGOTIABLE)** | 纯 HTML/CSS/原生 JS 根目录直发；无构建/框架/后端；系统等宽字体；内联 SVG 像素图形；0 外部运行时请求；核心资源预算 ≤ 307,200 bytes（300 KiB）；本地 `python -m http.server` 即可预览 | ✅ PASS |
| **II. Monochrome Pixel Identity & Original Fictional IP** | 纯灰度设计令牌（R=G=B）+ 深色单色底；无彩色 Emoji/位图；全英文界面与元数据；原创虚构角色 Blue Monkey / Programmer Wukong（gorilla 本体）；表单/真实个人信息禁止，外链仅允许 CR-001 唯一 MDPro 推荐链接（宪法 v1.1.0 窄例外）；禁用第三方注册角色名与现代版权悟空造型 | ✅ PASS |
| **III. Accessibility & Progressive Enhancement (NON-NEGOTIABLE)** | 语义地标 + 唯一 h1 + 有序标题 + skip link；AA 对比度（文本配对实测 ≥7:1）；键盘全流程、`:focus-visible`、≥44×44 目标；320–1440+ 响应式与 200% 缩放；`prefers-reduced-motion`/`forced-colors`；无 JS 内容/导航可读，菜单与筋斗云渐进增强（筋斗云原生锚点降级）；`aria-expanded`/`aria-live` 播报 | ✅ PASS |
| **IV. Privacy, Minimalism & Performance by Default** | 0 Cookie/Storage/网络请求/表单/追踪；彩蛋状态仅内存；YAGNI 仅单页 + 1 彩蛋；英文 SEO/分享元数据仅自引用 URL；审计 0 控制台错误 | ✅ PASS |
| **V. Spec-Driven Development & Human Gates (NON-NEGOTIABLE)** | 已按 assess → specify → clarify → plan 顺序推进；制品全部落 `.specify/`；GATE-0/1/2/2b 通过，本阶段停在 GATE-3；后续 tasks 将标 `[P]`/依赖/目标文件路径；analyze 通过后才 implement | ✅ PASS |

**Pre-Phase 0 Gate Result**: PASS — 无违规项，无需 Complexity Tracking 例外。
**Post-Phase 1 Design Re-check**: PASS — Phase 0/1 产出的文件结构、界面契约、数据模型与内容规格均未引入违反宪法的新增依赖、外链、彩色、持久化或范围扩张。

## Project Structure

### Documentation (this feature)

```text
.specify/specs/001-gorilla-programmer-site/
├── spec.md              # 功能规格（含 Clarifications + CR-001，FR-001~FR-023，SC-001~SC-013）
├── clarify-report.md    # Clarify 5 题记录与覆盖摘要
├── checklists/
│   └── requirements.md  # 规格质量清单（16/16 通过）
├── plan.md              # 本文件（/speckit.plan 输出）
├── research.md          # Phase 0 输出：技术/设计决策 D-01 ~ D-10
├── data-model.md        # Phase 1 输出：内容实体、DOM hooks、校验规则
├── content-spec.md      # Phase 1 输出：全部英文定稿文案（Q5 / FR-022 内容规格；含 §7.2 CR-001 MDPro 推荐块）
├── contracts/
│   └── ui-contract.md   # Phase 1 输出：DOM/交互/无障碍/验证接口契约
├── quickstart.md        # Phase 1 输出：端到端验收指南（V1~V9、E1~E8、线上验收）
└── tasks.md             # Phase 2 输出（/speckit.tasks 生成，本阶段不创建）
```

### Source Code (repository root)

```text
bluewukong.github.io/
├── index.html           # 新单页站点（替换旧 Trae Solo 教程内容，UTF-8）
├── style.css            # 纯灰度像素风样式（:root 令牌、响应式、reduced-motion、forced-colors）
├── app.js               # 极简原生 JS：移动端菜单渐进增强 + 筋斗云彩蛋（内存状态、无存储/网络）
├── favicon.svg          # 黑白灰像素大猩猩头图标
├── .nojekyll            # 跳过 Jekyll，纯静态直发
├── README.md            # 更新：站点定位、本地预览、验证、目录与发布说明
├── scripts/
│   └── verify-site.py   # Python 标准库静态验证脚本（零依赖、可 CI/本地运行）
└── .specify/            # SDD 制品（评估、规格、计划、任务、分析、门控跟踪）
```

**Structure Decision**: 选择**仓库根目录单项目静态布局**（无 `src/`、`backend/`、`frontend/` 分层）。原因：GitHub Pages 用户站点从仓库根直接发布，所有站点文件（HTML/CSS/JS/SVG）保持在根目录最简；开发期验证工具收敛在 `scripts/`，SDD 文档保持在 `.specify/` 且不影响站点发布内容（隐藏目录不被静态服务暴露为导航入口）。不选择多项目/前后端模板，因项目无后端且仅 1 页。

## Phase 0 & Phase 1 Outputs

| 制品 | 关键内容 |
|------|----------|
| [research.md](./research.md) | D-01 技术栈与文件结构；D-02 纯灰度令牌与实测对比度；D-03 内联 SVG 像素资产；D-04 系统等宽字体；D-05 导航/无 JS 降级；D-06 筋斗云交互模式；D-07 分享元数据；D-08 内容规格治理；D-09 零依赖验证脚本；D-10 GitHub Pages 发布。所有 unknown 已消除（0 `NEEDS CLARIFICATION`） |
| [data-model.md](./data-model.md) | Site、CharacterPersona、Section、SkillCategory/SkillItem、ProjectCard、ManifestoLaw、HabitatEntry、ShareMetadata、SomersaultEgg/EasterEggState 的字段、约束、DOM hooks 与验证映射 |
| [content-spec.md](./content-spec.md) | 全部英文定稿文案：Meta/导航/品牌、Hero、About（3 段 + 3 标签）、Skills（3 类 12 项 + 1–5 香蕉刻度）、Works（4 张虚构卡、非链接状态）、Manifesto（5 条 + §7.2 MDPro 推荐块 CR-001）、Habitat（4 条纯文本、无外链）、Footer/筋斗云文案与 `pickQuip(count)` 规则、无障碍英文标签、禁用内容清单 |
| [contracts/ui-contract.md](./contracts/ui-contract.md) | 资源与文档契约、DOM 结构与必需 ID、标题层级、导航与移动菜单渐进增强、筋斗云交互契约、内容 DOM hooks、无障碍/视觉令牌、元数据契约、验证映射 |
| [quickstart.md](./quickstart.md) | 前置条件、本地预览命令、自动检查 V1~V9、手工交互验收（首访测试、内容核对、彩蛋 E1~E8、无 JS、键盘/AT、五档视口、Lighthouse 审计、灰度/元数据抽查）、线上 SC-011 验收命令、验收记录模板与故障排查 |

## 关键实现约定（供 tasks / implement 遵循）

1. **文案零漂移**：`index.html` 所有用户可见文本与 `content-spec.md` 逐字一致；实现期间不允许出现占位符或旧教程残留。
2. **纯灰度校验**：`style.css` 与内联 SVG/属性只使用 `research.md` D-02 的灰度令牌或 `#0a0a0a`/`#f7f7f7`/`#ffffff`/`#a3a3a3` 等 R=G=B 值；`currentColor`、`transparent`、`inherit` 允许；不得出现彩色命名色/Emoji。`#737373` 及更暗值仅限非文本装饰。
3. **JS 边界**：`app.js` 只做两件事——移动菜单开合（`aria-expanded`、Escape、点击链接关闭）与筋斗云（计数、台词、回顶部、reduced-motion 立即跳转）；不读写存储、不发请求、不引入第三方；无 JS 时页面完全可读可用。
4. **渐进增强与降级**：无 JS 时菜单按钮 `hidden`、导航默认可见；筋斗云为原生 `<a href="#home">`；`#cloud-quip` 初始为空并预留 `min-height`。
5. **验证脚本分层**：`scripts/verify-site.py` 为纯静态解析断言（不启动浏览器）；浏览器行为/审计场景由 `quickstart.md` 手工 + DevTools 完成并在验收记录中留档。
6. **发布与验收**：负责人公开仓库/启用 Pages 后执行 SC-011 线上探测；若暂未完成，仅 SC-011 记 blocked，不阻塞本地 SC-001~SC-010、SC-012、SC-013 验收，并在 GATE-6 明示。CR-001（2026-12-26）：Manifesto 内新增 MDPro 趣味推荐块与全站唯一外链，宪法同步升至 v1.1.0（窄例外），验收含 SC-013。

## Risks & Mitigations

| 风险 | 应对 |
|------|------|
| 文案在实现时被改动导致 spec/content-spec 漂移 | `verify-site.py` 关键片段断言 + GATE-3 负责人定稿 content-spec + tasks 单列文案校对任务 |
| 灰度值误用偏色（如沿用旧 `#0d1117`） | 验证脚本扫描 CSS/SVG 颜色 R=G=B；代码审查清单 |
| 移动菜单/彩蛋在无 JS 或键盘下失效 | 采用原生 `<a>`/`hidden`+`js` 类方案；quickstart E2/E7 与 4.4/4.5 强制验收 |
| Lighthouse Accessibility 掉分（对比度/目标尺寸/层级） | 令牌全部 ≥7:1；≥44px 目标；唯一 h1 + 有序 h2/h3；图标 `aria-hidden`；在实现任务中安排审计修复 |
| SVG 像素画实现耗时超预期 | 采用简化的 16×16 像素网格（大头像、云、香蕉、金箍棒装饰），图标以 `<symbol>` 复用；无位图/第三方素材 |
| GitHub Pages 私有仓库限制导致无法上线 | 负责人确认仓库可见性；未就绪时 SC-011 记 blocked，本地验收照常完成 |
| 验证脚本在 Windows 控制台编码问题 | 脚本内部强制 UTF-8 输出/读取（`sys.stdout.reconfigure(encoding='utf-8')`），文件全部 UTF-8 无 BOM |

## Complexity Tracking

> **不存在宪法违规项，本表有意留空。**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| — | — | — |

## Phase 2 Preview（待 GATE-3 通过后由 `speckit.tasks` 生成）

预计按用户故事与依赖拆分为以下任务组（非最终清单，最终以 `tasks.md` 为准）：

1. **Setup & 基线**：确认 `.specify/` 纳入版本跟踪、清理旧站点基线、创建 `.nojekyll`。
2. **US1（P1）Hero + About**：建立语义骨架与设计令牌、纯灰度样式、像素 SVG sprite/头像、Hero 文案与 CTA、About 三段 + 3 标签。
3. **US2（P1）内容与导航**：移动菜单渐进增强、6 锚点与 `scroll-padding-top`、Skills/Works/Manifesto/Habitat 内容与样式。
4. **US3（P2）分享与可达**：元数据/OG/Twitter/favicon、响应式与可访问性细化、无障碍审计修复。
5. **US4（P3）筋斗云彩蛋**：页脚云朵、`pickQuip`、live region、reduced-motion、无 JS 降级。
6. **验证与发布**：`scripts/verify-site.py`、quickstart 全量验收记录、`README.md` 更新、GATE-6 线上验收（SC-011）。

## Completion Report (Plan Phase)

- **Branch**: `001-gorilla-programmer-site`
- **IMPL_PLAN**: `.specify/specs/001-gorilla-programmer-site/plan.md`
- **Generated artifacts**: `research.md`、`data-model.md`、`content-spec.md`、`contracts/ui-contract.md`、`quickstart.md`（均由 `setup_plan.py --json` 生成 plan.md 模板后回填）
- **Constitution Check**: Pre-Phase 0 PASS / Post-Phase 1 PASS（无违规、无复杂度例外）
- **Unresolved clarifications**: 0
- **Extension hooks**: 无 `.specify/extensions.yml`，按规程跳过
- **GATE-3**: ⏳ 等待负责人在 GATE-3 审阅并确认 `plan.md` 与 `content-spec.md`（尤其 §12 审阅检查点）
