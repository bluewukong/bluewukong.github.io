# Specification Analysis Report — 001-gorilla-programmer-site

| 字段 | 内容 |
|------|------|
| 命令 | `speckit.analyze`（`.opencode/commands/speckit.analyze.md`） |
| 日期 | 2026-12-26 |
| 分析范围 | `spec.md`、`plan.md`、`tasks.md`、`data-model.md`、`contracts/ui-contract.md`、`content-spec.md`、`quickstart.md`、`research.md`、`.specify/memory/constitution.md`（Round 1–2 时 v1.0.0；Round 4 CR-001 后 v1.1.0） |
| 前置检查 | `check_prerequisites.py --json --require-spec --require-tasks --include-tasks` 成功；`AVAILABLE_DOCS = research.md, data-model.md, contracts/, quickstart.md, tasks.md`；无 `.specify/extensions.yml` 扩展 hooks（按规程跳过） |
| 写入范围说明 | Round 1 为只读分析；Round 2 按负责人批准完成文档回写修复：`spec.md`、`plan.md`、`research.md`、`data-model.md`、`contracts/ui-contract.md`、`content-spec.md`、`quickstart.md`、`tasks.md` 与本报告、门控跟踪 `.specify/assess/README.md`；**未修改任何站点代码文件**（`index.html`/`style.css`/`app.js` 等仍为原状） |
| 门控 | **GATE-5：✅ 复检通过（Round 2：0 CRITICAL / 0 HIGH / 0 MEDIUM / 0 LOW），⏳ 待负责人人工确认后进入 `speckit.implement`** |

## Re-Analysis Round 2 (Post-Remediation, 2026-12-26)

负责人确认执行修复后，已对 Round 1 的 9 项发现逐项回写文档并复检；**全部关闭，无新增问题**：

| Finding | Round 1 Severity | Round 2 Status | 修复落点 / 复检证据 |
|---------|------------------|----------------|----------------------|
| C1 品牌链接 back-to-top 语义冲突 | HIGH | ✅ Closed | `spec.md` FR-010 明确品牌链接仅作 Home 锚点（home 语义、禁止 back-to-top 语义）；`content-spec.md` §1/§10 改为 `Blue Monkey — home`；`contracts/ui-contract.md` DOM 示例 + §3.1 说明；`tasks.md` T004 同步；全文档扫描品牌 `back to top` 残留 = 0（筋斗云 `aria-label` 保留 back to top 语义合法） |
| A1 台词“短暂显示”歧义 | MEDIUM | ✅ Closed | `spec.md` US4/FR-015 改为“显示并更新…台词保留至下一次触发或页面刷新，不自动隐藏”；`data-model.md` `SomersaultEgg.liveRegion`、`contracts/ui-contract.md` §4、`content-spec.md` §9 `quipPersistence`/§9.2、`quickstart.md` §4.3、`tasks.md` T025、`research.md` D-06 全部统一为无自动隐藏超时 |
| C2 SC-001 样本量不一致 | MEDIUM | ✅ Closed | `quickstart.md` §4.1 改为“请 5 名未见过页面的测试者”，与 `spec.md` SC-001（5 名中至少 4 名）、`tasks.md` T011（5-person）及 §6 记录模板（n=5）一致；“3–5 名”残留 = 0 |
| G1 SC-004 渲染灰度自动化缺口 | MEDIUM | ✅ Closed | `spec.md` SC-004 改为“源码/内联样式颜色值 R=G=B 由自动化静态检查；渲染画面无彩色相/彩色 Emoji 由人工截图/取色抽查并按 quickstart §4.8 记录”；`quickstart.md` V4 标明静态部分、§4.8 标明 SC-004 渲染部分；`contracts/ui-contract.md` §8 映射更新；`tasks.md` T022/T028/T030 明确静态 vs 渲染分工 |
| U1 T028 禁用词枚举不全 | LOW | ✅ Closed | `tasks.md` T028、`contracts/ui-contract.md` §5、`quickstart.md` V3/V9 逐项枚举：`Trae Solo`、旧锚点 `id="intro"`/`id="setup"`/`id="basic"`/`id="advanced"`/`id="agent"`/`id="mcp"`/`id="examples"`、`King Kong`、`Donkey Kong`、`Black Myth`、`Lorem ipsum`、`[TBD]`、`TODO` |
| A2 300 KB 单位歧义 | LOW | ✅ Closed | `spec.md` FR-018/SC-008、`plan.md`、`research.md`、`data-model.md` `Site.resourceBudget`、`contracts/ui-contract.md` §6、`quickstart.md` V6/§6、`tasks.md` T028/T030 全部统一为“≤ 307,200 bytes（300 KiB）”；非规范性历史记录 `clarify-report.md` 保留原“≤300 KB”摘要不影响验收条款 |
| A3 T004 “placeholder use” 措辞 | LOW | ✅ Closed | `tasks.md` T004 改为引用由 T005 定义的 `#px-gorilla` symbol（说明 T005 完成后图标才渲染），已无 “placeholder use” 字样，且不再与 FR-021 冲突 |
| A4 “像素风审美”不可测 | LOW | ✅ Closed | `spec.md` FR-012 增补可检查像素风基线（整数网格硬边像素图形、直角/硬边边框、等宽字体、无平滑渐变或模糊阴影）；`contracts/ui-contract.md` §6 新增“像素风基线（可检查）”行；`quickstart.md` §4.8 增加像素风基线检查项；`tasks.md` T021/T022/T030 纳入检查 |
| D1 对比度要求重复定义 | LOW | ✅ Closed | `spec.md` FR-012 删除重复对比度条款并统一引用“文本与背景对比度要求统一见 FR-014”；FR-014 保留“正文 ≥ 4.5:1、大号文字 ≥ 3:1（WCAG AA）”；`contracts/ui-contract.md` §6 令牌对比度均 ≥7:1 不变 |

**Round 2 复核结果**：Round 1 的 9 项发现全部 Closed；未发现新冲突、歧义、重复、遗漏或宪法违规；`tasks.md` 仍为 32 个任务（ID 连续、格式合法、0 条格式错误），`data-model.md` 受限字段引用仍为 54/54，需求覆盖仍为 34/34（100%）。

**Round 3（Implement 期间新发现并即时修复）**：
1. 实现 T025 时发现 `content-spec.md` §9.1 的轮换公式 `idx = (count - 2) % 4` 与示例 `6 → Clouds: slightly ruffled.` 不一致（按公式 count=6 应为 idx 0 → `Up, up, and back to the top!`；idx 3 的 `Clouds: slightly ruffled.` 首次出现在 count=9）。按质量门规则先回写 `content-spec.md` §9.1 示例与公式对齐（`6 → Up, up...`、`9 → Clouds: slightly ruffled.`），`data-model.md`、`tasks.md` T025 公式与 `app.js` 实现保持一致；此修订仅修正示例文本，不改变 FR/SC 或任务数。
2. 实现 T020/校验脚本时发现标题层级描述有误：Hero 占唯一 `<h1>`，其余 5 个核心板块各 1 个 `<h2>`（共 **5** 个 h2），此前 `contracts/ui-contract.md` §2.2 写“6 个 h2”、`quickstart.md` §4.5 写“6 个 h2”与 `data-model.md` §2.3 表述不一致。已按 HTML 语义与 spec FR-014/US 结构回写修正为“1 h1 + 5 h2 + h3”，并同步校验脚本 V1 断言（exactly 5 h2）；不改变 FR/SC 或任务数。

**Round 4（CR-001，2026-12-26，owner 变更请求）**：负责人要求“用一个有趣的方式推荐读者去使用 MDPro（https://github.com/bluewukong/MDPro）”。该需求与既有“全站零外链”及宪法 v1.0.0 原则 II 冲突；按质量门规则先完成变更回写再实现：
- 宪法 v1.0.0 → **v1.1.0**（MINOR：原则 II/IV 与验证条款加入唯一 owner 批准 MDPro 外链窄例外，仍禁表单/追踪/外部运行时资源/其余外链）。
- `spec.md`：US2 场景 8、FR-023、SC-013、Edge Cases/Assumptions/MDPro Promo 实体；`plan.md`/`research.md` D-11/`data-model.md` §2.11（`MdproPromo` 9 字段）/`contracts/ui-contract.md` §1/§2/§2.4/§5/§8/`content-spec.md` §7.2（趣味英文文案）/`quickstart.md` V2+§4.2+§6/`tasks.md` Phase 8 T033–T037。
- 实现：`index.html` Manifesto 底部 `<aside data-mdpro-promo>` + 全站唯一外链（`target="_blank" rel="noopener noreferrer"`、可见 `(opens in a new tab)`）；`style.css` 灰度像素卡片样式；`scripts/verify-site.py` 扩展断言；`README.md` 更新。
- 复检结果：0 CRITICAL / 0 HIGH / 0 MEDIUM / 0 LOW；需求覆盖 **36/36**（23 FR + 13 SC）；受限字段 **63/63**（54 + MdproPromo 9 字段）均有显式引用；任务 **37/37**（32 + CR-001 5）格式合法；`verify-site.py` **92/92 PASS**；Chrome CDP **28/28 PASS**；SC-013 通过；无新增冲突/遗漏。

---

## Specification Analysis Report（Round 1 发现清单快照，共 9 项，均已关闭）

| ID | Category | Severity | Location(s) | Summary | Recommendation |
|----|----------|----------|-------------|---------|----------------|
| C1 | Inconsistency | **HIGH** | `spec.md` L122（FR-010）；`content-spec.md` L26、L205；`contracts/ui-contract.md` L38；`data-model.md` §2.1 相关；`tasks.md` T004、T006 | FR-010 规定“返回顶部入口 MUST 由页脚唯一的筋斗云彩蛋触发器承担（不另设第二个返回顶部控件）”，但品牌链接的英文无障碍名称被定义为 `Blue Monkey — back to top` 且 `href="#home"`，语义上是第二个“返回顶部”控件；契约与文案和 FR-010 冲突，验收时无法同时满足 | 将品牌链接 `aria-label` 改为不含 back-to-top 语义的文本（如 `Blue Monkey — home` / `Go to Home section`），并同步 `content-spec.md` §1/§10、`contracts/ui-contract.md` §2 DOM 示例、`tasks.md` T004/T006；确认“返回顶部”语义仅属于筋斗云，避免第二返回顶部控件 |
| A1 | Ambiguity | **MEDIUM** | `spec.md` L87（US4 验收 1）、L127（FR-015）；`data-model.md` §2.9 `SomersaultEgg.behavior/liveRegion`；`contracts/ui-contract.md` §4；`content-spec.md` §9.2；`quickstart.md` §4.3；`tasks.md` T025 | spec 两处使用“**短暂**显示英文俏皮台词”，但 data-model/contract/tasks/content-spec 均规定台词写入 `#cloud-quip` 后保留至下一次触发或刷新重置，未定义任何自动消失时长或清除规则；“短暂”与现行契约不一致，可能导致实现与测试判定分歧 | 二选一并全局统一：①将 spec 的“短暂显示”改为“显示/更新台词（保留至下次触发或刷新）”（推荐，与现契约一致）；或②在 spec/data-model/contract/content-spec/tasks 明确定义隐藏超时（如 4 秒）及测试场景 |
| C2 | Inconsistency | **MEDIUM** | `spec.md` L153（SC-001）；`quickstart.md` L64、L66、§6 记录模板；`tasks.md` T011 | SC-001 要求“5 名首次访问者中至少 4 名（≥80%）”，T011 与 quickstart §6 按 n=5 执行；但 quickstart §4.1 写“请 **3–5 名**未见过页面的测试者”，随后通过线仍要求“5 人中至少 4 人”，样本量范围与验收阈值自相矛盾（若只测 3 人或 4 人无法按 5 人标准判定） | 统一为固定 5 名测试者（推荐，≥4 名通过）；修改 `quickstart.md` §4.1 的“3–5 名”为“5 名”；或调整 SC-001 为“3–5 名中 ≥80%”并同步 T011/quickstart §6 记录模板 |
| G1 | Coverage Gap | **MEDIUM** | `spec.md` L156（SC-004）；`tasks.md` T028（L127）、T022（L99）；`quickstart.md` §4.8 | SC-004 表述为“**自动化检查**中不存在饱和色块/彩色 Emoji”；但任务 T028 只计划对 `style.css`/内联 SVG 属性做静态 R=G=B 颜色值扫描与 Emoji 码点扫描，无法捕获浏览器渲染产物（如默认控件高亮、抗锯齿以外的系统色）；渲染层面的灰度检查在 quickstart §4.8 仅为手工截图/取色，缺少对应自动化任务或降级说明 | 二选一：①将 SC-004 修订为“源码颜色值 100% 灰度（自动化静态检查）+ 渲染画面无彩色相（人工/截图验收）”，在 spec/tasks/quickstart 对齐；②补充自动化渲染取色验证任务（不引入 npm 约束前提下可说明选用工具或手动记录） |
| U1 | Underspecification | LOW | `tasks.md` T028（L127）；`spec.md` FR-002、FR-021；`content-spec.md` §11 | T028 描述禁用词检测时仅写 “forbidden terms/old anchors (`Trae Solo` etc.) = 0”，“etc.” 未枚举 FR-002/FR-021/content-spec §11 的关键禁用项（`King Kong`、`Donkey Kong`、`Black Myth`、`Lorem ipsum`、`[TBD]`、`TODO` 等），实现脚本可能漏检；T031 仅人工 diff，覆盖不稳定 | 在 `tasks.md` T028 与 `contracts/ui-contract.md` §5 / `quickstart.md` V9 中逐项列出禁用词列表，并由 verify 脚本逐项断言为 0 |
| A2 | Ambiguity | LOW | `spec.md` L130（FR-018）、L160（SC-008）；`data-model.md` L46 `Site.resourceBudget`；`research.md` D-02/D-09；`quickstart.md` L51、L159 | “≤300 KB”单位未明确：`data-model.md`/plan/quickstart 取 `307200 bytes`（=300 KiB=307.2 KB 十进制），而 spec 字面“300 KB”按十进制为 300,000 bytes；两者相差 7,200 bytes，验收阈值存在歧义 | 在 `spec.md` FR-018/SC-008 明确写为“≤ 307,200 bytes（300 KiB，未压缩）”，与 data-model `Site.resourceBudget` 和 quickstart V6 统一 |
| A3 | Ambiguity | LOW | `tasks.md` T004（L42）、T005（L43）；`spec.md` FR-021；`contracts/ui-contract.md` §2 | T004 将品牌内图标引用写作 “`#px-gorilla` placeholder use”，但 symbol 实际由依赖它的后续任务 T005 定义；术语 “placeholder” 与 FR-021 禁止占位内容的规定相冲突，易被误读为可留占位符，且 T004 完成时 `<use>` 目标尚未存在（依赖方向未在 T004 内提示） | 将 T004 措辞改为“品牌链接包含 SVG `<use href="#px-gorilla" aria-hidden="true">`（symbol 由 T005 定义，T005 完成后方可验证图标渲染）”，避免 placeholder 用语 |
| A4 | Ambiguity | LOW | `spec.md` L124（FR-012）；`research.md` D-03；`contracts/ui-contract.md` §6；`quickstart.md` §4.8 | FR-012 要求“MUST 延续像素风审美”，属于主观形容词，缺少可客观核验的标准；目前像素风仅由 research D-03（内联 16×16 SVG、crispEdges）与人工视觉验收承载，自动化与验收判定不明确 | 在 `contracts/ui-contract.md` §6 与 `quickstart.md` §4.8 增加可检查的像素风基线（如：SVG 像素图形使用 `shape-rendering="crispEdges"` + 整数网格 `<rect>`；硬边像素边框/零或直角圆角；等宽字体标题；无平滑渐变/阴影模糊），并在 FR-012 引用该契约 |
| D1 | Duplication | LOW | `spec.md` L124（FR-012）、L126（FR-014）；`research.md` D-02 | 对比度 AA 要求在两处重复定义：FR-012 写“文本与背景对比度 MUST 满足 WCAG AA”，FR-014 又写“正文对比度 ≥ 4.5:1、大号文字 ≥ 3:1”；两处一致但存在未来修改不同步的漂移风险 | 保留一处规范定义（建议 FR-014 定义比值/AA，FR-012 仅引用 FR-014），或合并去重后重新编号确认引用关系 |

> **Round 2 状态**：以下 9 项均已在 Round 2 修复并关闭（见上方 Re-Analysis Round 2 表）；本表作为修复前快照保留以便追溯。

**最优问题（Top issues）**：C1（HIGH，返回顶部控件语义冲突）→ 必须在实现前修复；A1、C2、G1（MEDIUM）→ 建议在同一轮修复；其余 LOW 可在同轮顺手收敛。

**Constitution Alignment Issues:** 无 CRITICAL 违规。五条宪法原则（I 静态零构建、II 单色像素与原创虚构 IP、III 无障碍与渐进增强、IV 隐私极简与性能、V SDD 与人工门控）在 `plan.md`、`contracts/ui-contract.md`、`tasks.md` 中均有对应约束与验收任务；未发现违反宪法 MUST 的要求（本清单问题均为 spec/契约/任务一致性层面，不涉及宪法冲突）。

**Unmapped Tasks:** 无。32 个任务均可映射到至少一个 FR/SC 或宪法门控流程（T001→FR-019；T002→FR-001 基线证据；T032→宪法 V 门控与 SC-011 证据）。

---

## Coverage Summary Table（FR-001 ~ FR-022、SC-001 ~ SC-012）

| Requirement Key | Has Task? | Task IDs | Notes |
|-----------------|-----------|----------|-------|
| FR-001 替换旧教程 | Yes | T002, T028, T031 | T002 记录旧标记基线；T028 静态断言旧 ID/词为 0；T031 逐字 diff |
| FR-002 原创虚构 IP 约束 | Yes | T007, T008, T028, T031 | Blue Monkey / Programmer Wukong / gorilla / 虚构声明；禁用 IP 词条见 U1 需枚举 |
| FR-003 单页 7 区域顺序 | Yes | T004, T007, T008, T013, T014, T015, T024 | Hero→About→Skills→Works→Manifesto→Habitat→Footer |
| FR-004 Hero 元素 | Yes | T007, T009, T011 | 主称号/别名/Slogan/视觉标识/双 CTA |
| FR-005 About 内容 | Yes | T008, T010, T011 | 3 段 + 恰好 3 个 persona tags + 虚构声明 |
| FR-006 Skills 数量与刻度 | Yes | T013, T016, T017, T028 | 3 类 12 项，`data-banana-tier` 1–5 + 文本 `N / 5 bananas` |
| FR-007 Works 非链接卡片 | Yes | T014, T016, T017, T028 | 4 卡 3–6 范围、无 `<a>`/URL、状态纯文本 |
| FR-008 Manifesto | Yes | T015, T016, T017 | 5 条编号英文信条 |
| FR-009 Habitat 纯文本无外链 | Yes | T015, T017, T028 | 4 条 `data-habitat-entry`，无 URL/邮箱/表单 |
| FR-010 导航与唯一返回顶部 | Yes | T004, T006, T012, T017, T024 | **C1：品牌 `aria-label` 含 back to top 与“唯一返回顶部”冲突** |
| FR-011 纯英文界面/元数据 | Yes | T004, T019, T022, T028, T031 | `lang=en` + verify CJK=0 |
| FR-012 灰度/深色底/AA/像素风 | Yes | T003, T009, T010, T016, T018, T021, T026, T028 | **A4 像素风主观 + D1 对比度重复定义** |
| FR-013 响应式/五档/44px | Yes | T003, T006, T009, T010, T016, T021, T022 | 320/375/768/1280/1440 与 200% 缩放 |
| FR-014 无障碍/键盘/跳过链接 | Yes | T003, T004, T006, T007, T020, T021, T024, T026 | 语义地标、唯一 h1、焦点、reduced-motion |
| FR-015 筋斗云彩蛋 | Yes | T024, T025, T026, T027 | **A1：“短暂显示”与无超时契约冲突** |
| FR-016 元数据/favicon | Yes | T018, T019, T022, T028 | title/description/OG/Twitter/canonical/favicon；无 og:image |
| FR-017 无 JS 可读可导航 | Yes | T006, T012, T017, T024, T027 | 菜单 `hidden`+`js` 类、云朵原生锚点 |
| FR-018 纯静态/预算 | Yes | T003, T028, T030 | **A2：300 KB 单位歧义（300,000 vs 307,200 bytes）** |
| FR-019 上线 GitHub Pages | Yes | T001, T023, T030, T032 | `.nojekyll` + 线上探测 + blocked 处理 |
| FR-020 README 更新 | Yes | T029 | 本地预览/验证/发布说明 |
| FR-021 无占位内容 | Yes | T028, T031 | **U1：T028 禁用词枚举不全**；**A3：T004 “placeholder” 用词** |
| FR-022 内容规格治理 | Yes | T002, T019, T030, T031 | content-spec 已产出于 plan；T031 逐字 diff；GATE-3 已确认 |
| SC-001 5 秒首访测试 | Yes | T011, T030 | **C2：quickstart 样本量 3–5 与 SC-001 的 5 人冲突** |
| SC-002 导航/锚点/零外链 | Yes | T013, T014, T015, T017, T028 | verify-site.py 静态断言 |
| SC-003 纯英文 | Yes | T022, T028 | CJK=0 静态断言 |
| SC-004 灰度/无彩色 Emoji | Yes | T028, T022 | **G1：自动化仅静态颜色/码点，渲染检查仅手工 §4.8** |
| SC-005 五档视口/44px | Yes | T009, T010, T016, T021, T022 | quickstart 4.6 |
| SC-006 无障碍审计 | Yes | T020, T021, T022, T030 | Lighthouse/axe 0 critical/serious；键盘流程 |
| SC-007 质量审计四项 ≥90 | Yes | T022 | Mobile & Desktop 模拟 |
| SC-008 体积/零外域请求 | Yes | T028, T030 | **A2：单位歧义** |
| SC-009 无 JS/0 控制台错误 | Yes | T011, T017, T022, T027, T028 | quickstart 4.4 + DevTools |
| SC-010 彩蛋发现率/行为 | Yes | T027, T030 | E1–E8 + 5 人测试 ≥3/5 |
| SC-011 线上 HTTPS 200 | Yes | T023, T030, T032 | 平台未就绪可记 blocked（SC-011 属负责人依赖） |
| SC-012 维护者 10 分钟改卡片 | Yes | T030 | quickstart §6 计时记录模板 |

**Requirement coverage**: 34 / 34（100%）有至少 1 个任务；0 个未覆盖需求；2 项带问题标注（SC-004 G1、SC-001 C2）；3 项配置/预算类需求存在 LOW 歧义（FR-012 A4/D1、FR-018/SC-008 A2）。

---

## Constrained-Field Coverage（`data-model.md`）

> 受限字段总数 **54**；有显式 `data-model.md` + `Entity.field` 引用的字段 **54 / 54（100%）**；未解析引用 **0**；与任务描述约束矛盾 **0**（T018 的 favicon 两色限定属任务级合法收窄，已明示 “ONLY `#0a0a0a` and `#f7f7f7`”，与 data-model “仅黑白灰” 不冲突）。

| Field (`Entity.field`) | Canonical Location | Implementing Task IDs | Coverage / Consistency Notes |
|------------------------|--------------------|-----------------------|------------------------------|
| `Site.htmlLang` | `data-model.md` §2.1 | T004, T028 | 一致 |
| `Site.title` | §2.1 | T004, T019, T020 | 一致（title 在骨架先设，T019 完整元数据） |
| `Site.metaDescription` | §2.1 | T019, T028 | 一致（≤160 chars） |
| `Site.structure` | §2.1 | T007, T008, T013, T014, T015, T024 | 顺序固定一致 |
| `Site.landmarks` | §2.1 | T004, T020, T022 | 一致 |
| `Site.navItems` | §2.1 | T004, T012, T017 | 6 项一致 |
| `Site.resourceBudget` | §2.1 | T028, T030 | 阈值 307200 bytes；**A2 提示 spec “300 KB”需统一表述** |
| `CharacterPersona.primaryTitle` | §2.2 | T004, T007 | 一致 |
| `CharacterPersona.alias` | §2.2 | T004, T007 | 一致 |
| `CharacterPersona.species` | §2.2 | T007 | 一致 |
| `CharacterPersona.fictional` | §2.2 | T008 | 一致 |
| `CharacterPersona.slogan` | §2.2 | T007 | 一致 |
| `CharacterPersona.personaTags` | §2.2 | T008 | 恰好 3 项一致 |
| `CharacterPersona.visualAltLabel` | §2.2 | T007 | 一致 |
| `CharacterPersona.ipGuardrails` | §2.2 | T008, T031 | 一致；**U1 建议 T028 枚举禁用词** |
| `Section.key` | §2.3 | T004, T024 | 一致 |
| `Section.id` | §2.3 | T004, T008, T013, T014, T015, T024 | 一致 |
| `Section.heading` | §2.3 | T007, T008, T013, T014, T015 | 一致（唯一 h1 + h2 各节） |
| `Section.label` | §2.3 | T007 | 一致（装饰 eyebrow） |
| `Section.order` | §2.3 | T007, T008, T013, T014, T015 | 一致 |
| `SkillCategory.name` | §2.4 | T013 | 一致（3 类） |
| `SkillCategory.items` | §2.4 | T013, T028 | 一致（12 项 ≥8） |
| `SkillItem.name` | §2.4 | T013 | 一致 |
| `SkillItem.bananaTier` | §2.4 | T013, T028 | 一致（1–5） |
| `SkillItem.ratingText` | §2.4 | T013, T028 | 一致（`N / 5 bananas`） |
| `ProjectCard.name` | §2.5 | T014 | 一致（4 卡在 3–6 内） |
| `ProjectCard.blurb` | §2.5 | T014 | 一致 |
| `ProjectCard.tags` | §2.5 | T014 | 一致（每卡 3 个，2–4 内） |
| `ProjectCard.statusLabel` | §2.5 | T014 | 一致（纯文本非链接） |
| `ManifestoLaw.index` | §2.6 | T015 | 一致（5 条连续编号） |
| `ManifestoLaw.text` | §2.6 | T015 | 一致 |
| `HabitatEntry.label` | §2.7 | T015 | 一致（4 条） |
| `HabitatEntry.value` | §2.7 | T015 | 一致（纯文本无 URL/邮箱） |
| `ShareMetadata.canonical` | §2.8 | T019 | 一致（自引用） |
| `ShareMetadata.og:type` | §2.8 | T019 | 一致（website） |
| `ShareMetadata.og:url` | §2.8 | T019 | 一致 |
| `ShareMetadata.og:site_name` | §2.8 | T019 | 一致 |
| `ShareMetadata.og:title` | §2.8 | T019 | 一致 |
| `ShareMetadata.og:description` | §2.8 | T019 | 一致 |
| `ShareMetadata.twitter:card` | §2.8 | T019 | 一致（summary） |
| `ShareMetadata.twitter:title` | §2.8 | T019 | 一致 |
| `ShareMetadata.twitter:description` | §2.8 | T019 | 一致 |
| `ShareMetadata.theme-color` | §2.8 | T019, T003 | 一致（#0a0a0a 纯灰） |
| `ShareMetadata.favicon` | §2.8 | T018, T019 | 一致（T018 两色为合法收窄） |
| `ShareMetadata.og:image` | §2.8 | T019 | 一致（明确不设置） |
| `SomersaultEgg.trigger` | §2.9 | T024, T026, T027 | 一致（唯一 `<a href="#home">` ≥44px） |
| `SomersaultEgg.counter` | §2.9 | T024, T026 | 一致（初始 `Somersaults: 0`） |
| `SomersaultEgg.liveRegion` | §2.9 | T024, T026, T027 | **A1：spec “短暂显示”与保留至下次触发不一致** |
| `SomersaultEgg.quipSelection` | §2.9 | T025, T027 | 一致（72→10→5→1→轮换） |
| `SomersaultEgg.behavior` | §2.9 | T025, T027 | 一致（preventDefault/计数/回顶） |
| `SomersaultEgg.persistence` | §2.9 | T025, T027 | 一致（仅内存、无存储/网络） |
| `SomersaultEgg.edgeCases` | §2.9 | T025, T027 | 一致（顶部/连点/减弱动效/无 JS） |
| `EasterEggState.count` | §2.10 | T025 | 一致 |
| `EasterEggState.lastQuip` | §2.10 | T025 | 一致 |

---

## Metrics

### Round 1（修复前快照）
- **Total Requirements**: 34（FR-001 ~ FR-022 共 22；SC-001 ~ SC-012 共 12）
- **Total Tasks**: 32（Setup 2 / Foundational 4 / US1 5 / US2 6 / US3 6 / US4 4 / Polish 5；`[P]` 8）
- **Coverage %**: 34 / 34 = **100%**；受限字段 54 / 54 = **100%**
- **Ambiguity Count**: 4（A1/A2/A3/A4）· **Duplication Count**: 1（D1）· **Inconsistency Count**: 2（C1/C2）· **Coverage Gap Count**: 1（G1）· **Underspecification Count**: 1（U1）
- **Critical Issues Count**: 0 · **Severity Breakdown**: CRITICAL 0 · HIGH 1 · MEDIUM 3 · LOW 5

### Round 2（修复后复检 — 当前有效）
- **Total Requirements**: 34（FR-001 ~ FR-022 共 22；SC-001 ~ SC-012 共 12）
- **Total Tasks**: 32（Setup 2 / Foundational 4 / US1 5 / US2 6 / US3 6 / US4 4 / Polish 5；`[P]` 8）
- **Coverage %**: 34 / 34 = **100%**（需求有 ≥1 任务）；受限字段 54 / 54 = **100%** 有显式引用；未解析引用 0；约束矛盾 0
- **Ambiguity Count**: 0 · **Duplication Count**: 0 · **Inconsistency Count**: 0 · **Coverage Gap Count**: 0 · **Underspecification Count**: 0
- **Critical Issues Count**: 0 · **Severity Breakdown**: CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 0
- **Automated re-check**: 任务格式校验 32/32 合法、ID 连续 `T001`–`T032`；受限字段引用 54/54；旧冲突字符串（品牌 back to top、placeholder use、短暂显示、3–5 名、≤300 KB）在新规范文本中残留 = 0

### Round 4（CR-001 后 — 当前有效）
- **Total Requirements**: 36（FR-001 ~ FR-023 共 23；SC-001 ~ SC-013 共 13）
- **Total Tasks**: 37（T001–T037；`[P]` 8；CR-001 Phase 8 5 项）
- **Coverage %**: 36 / 36 = **100%**；受限字段 **63 / 63 = 100%**（54 + `MdproPromo` 9 字段）
- **Ambiguity / Duplication / Inconsistency / Coverage Gap / Underspecification**: 0 / 0 / 0 / 0 / 0
- **Severity Breakdown**: CRITICAL 0 · HIGH 0 · MEDIUM 0 · LOW 0
- **Verification**: `verify-site.py` 92/92 PASS；Chrome CDP 28/28 PASS；SC-013 通过；唯一外部 `<a>` 为 MDPro（target/rel/新标签提示正确），其余零外链、零外域运行时请求。

**Round 5（CR-002，2026-12-26，owner 请求：重绘更像大猩猩的头像）**：将 `#px-gorilla` 与 `favicon.svg` 重设计为 16×16 多灰阶像素大猩猩脸（灰毛/白眉脊/深色面罩/浅灰宽口鼻/宽鼻翼与嘴/对称眼神光），仅使用新增/既有灰阶令牌（R=G=B），保持 `crispEdges` 整数网格与零外部资源；同步 `research.md` D-02/D-03、`contracts/ui-contract.md` 色板、`tasks.md` T005/T018+Phase 9 T038、`verify-site.py` V4 favicon 色板校验（`#0a0a0a`/`#2e2e2e`/`#8a8a8a`/`#c7c7c7`/`#f7f7f7`/`#ffffff`）。复检结果：0 CRITICAL/HIGH/MEDIUM/LOW；需求 36/36、受限字段 63/63、任务 **38/38** 合法；`verify-site.py` **92/92 PASS**（核心资源 **48,343 bytes**）；Chrome CDP **28/28 PASS**；目视确认头像更符合大猩猩特征；已提交并推送上线。

---

## Next Actions

- **Round 2 复检通过（0 未决问题）**：已满足进入 `/speckit.implement` 的质量门前提。
- 流程：**GATE-5 等待负责人人工确认** → 确认后执行 `speckit.implement`（按 `tasks.md` Phases 1–7 顺序，先 Setup → Foundational → US1 → US2 → US3 → US4 → Polish；注意 T001–T032 依赖与 `[P]` 边界）→ 结束后停在 GATE-6 人工验收。
- 命令建议：`/speckit.implement`（需负责人先确认本复检报告）；无需再次修复 spec/plan/tasks。
- 非规范性历史记录说明：`clarify-report.md` 中 Round 1 摘要与本文档 Round 1 快照保留了修复前的 “≤300 KB” 等历史措辞，不参与验收；验收基线以 Round 2 更新后的 `spec.md`/`plan.md`/`contracts/ui-contract.md`/`content-spec.md`/`quickstart.md`/`data-model.md`/`tasks.md` 为准。

**Remediation offer**: Top issues 已在负责人确认后完成回写与复检；如对 Round 2 修订有进一步修改意见，可在 GATE-5 指出具体条目，我会按质量门规则继续回写并复检后再确认。
