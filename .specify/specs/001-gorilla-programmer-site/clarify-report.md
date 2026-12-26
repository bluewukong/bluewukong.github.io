# Clarify Report — 001-gorilla-programmer-site

| 字段 | 内容 |
|------|------|
| 阶段 | 阶段 3：Clarify（`speckit.clarify`） |
| 日期 | 2026-12-26 |
| 规程来源 | `.opencode/commands/speckit.clarify.md` |
| 规格文件 | `.specify/specs/001-gorilla-programmer-site/spec.md` |
| 前置检查 | `check_prerequisites.py --json --paths-only` 解析成功；无 `.specify/extensions.yml`（按规程跳过扩展 hooks）；`constitution.md` 当前仍为模板 |
| 门控状态 | **GATE-2：⏳ 等待人工确认进入 plan** |

## 1. 问答记录（共 5 题，均已采纳并回写 spec）

| # | 问题主题 | 负责人回答 | 落盘位置 |
|---|----------|------------|----------|
| Q1 | 角色名称及与“大猩猩程序员”设定如何统一 | Option A：本体为蓝色大猩猩程序员；主称号 **Blue Monkey**，别名/副标题 **Programmer Wukong**，"Monkey" 为自嘲式昵称 | `Clarifications`、US1、FR-002、FR-004、Key Entities、SC-001、Assumptions |
| Q2 | 黑白灰视觉基调 | Option A：仅深色单色底（近黑背景 + 白/灰前景），不提供浅色主题或切换 | `Clarifications`、FR-012、Assumptions |
| Q3 | 唯一轻量彩蛋的形式 | Option D（悟空主题）：页脚单色像素**筋斗云（Somersault Cloud）**，激活返回顶部 + 俏皮台词 + 会话内次数 +1，并作为唯一返回顶部入口 | `Clarifications`、US4（整体重写）、FR-010、FR-015、Key Entities、SC-010、Assumptions、Edge Cases |
| Q4 | Habitat 板块外链策略 | Option C：完全无外链——Habitat 全为虚构纯文本；Works 卡片也不用外部链接（非链接状态） | `Clarifications`、US2 验收 4/6、FR-007、FR-009、Key Entities、SC-002、Assumptions、Edge Cases |
| Q5 | 英文虚构文案由谁起草定稿 | Option A：AI 起草并写入 plan 阶段内容规格，负责人在 GATE-3 或 GATE-5 审阅一次性修改 | `Clarifications`、FR-022（新增）、Assumptions |

## 2. 更新的 spec 章节

- `## Clarifications` / `### Session 2026-12-26`（新增 5 条 Q/A）
- `User Scenarios & Testing`：US1 标题/正文/验收场景 1–4、US2 验收场景 4/6、US4 整体重写（6 条验收场景）
- `Edge Cases`：脚本禁用、筋斗云快速连续触发/顶部触发、外部链接为零、窄屏长单词/长 URL 措辞
- `Functional Requirements`：FR-002、FR-004、FR-007、FR-009、FR-010、FR-012、FR-015，新增 FR-022
- `Key Entities`：Character Persona、Project Card、Habitat Entry、Easter Egg State
- `Success Criteria`：SC-001、SC-002、SC-010
- `Assumptions`：角色命名与文案、视觉基调、虚构边界、彩蛋形式

## 3. 规格质量清单复检

- 文件：`.specify/specs/001-gorilla-programmer-site/checklists/requirements.md`
- 复检方式：按 `speckit.clarify.md` 步骤 9，对全部 checkbox 逐项重评估并对比前后快照。
- 通过数：**16/16 → 16/16**（无新增勾选、无回退、无未勾选项）。
- Checklist 内容未发生变化，因此文件未被改动。

## 4. 分类覆盖摘要

| 分类 | 状态 | 说明 |
|------|------|------|
| Functional Scope & Behavior | **Resolved** | 角色名称/主题、单页 7 区域、彩蛋与返回顶部职责已明确；Out of Scope 齐全 |
| Domain & Data Model | **Resolved** | 内容实体与术语规范明确；无持久化数据、无个人信息 |
| Interaction & UX Flow | **Resolved** | 导航/锚点偏移、移动菜单、筋斗云顶部触发/连续触发/无脚本降级均已定义 |
| Non-Functional Quality Attributes | **Resolved** | 深色单色底、AA 对比度、≤300 KB、0 外域请求、Lighthouse 等效审计 ≥90、减弱动态效果 |
| Integration & External Dependencies | **Resolved** | 完全无外链、无第三方资源；GitHub Pages 发布由负责人操作，已入 FR-019/SC-011 |
| Edge Cases & Failure Handling | **Resolved** | 无脚本、顶部触发、强制颜色、缩放、分享元数据仅指向本站等已覆盖 |
| Constraints & Tradeoffs | **Resolved** | D1-B~D8 决策、纯静态、零构建/极轻依赖、黑白灰、纯英文均已落盘 |
| Terminology & Consistency | **Resolved** | 统一术语：Blue Monkey / Programmer Wukong / gorilla（Monkey 为自嘲昵称） |
| Completion Signals | **Resolved** | SC-001 ~ SC-012 可度量；FR-021/FR-022 约束无占位与文案可追溯 |
| Misc / Placeholders | **Resolved** | spec 无 `[NEEDS CLARIFICATION]`、无 `[TBD]`；具体文案在 plan 阶段作为内容规格产出 |

## 5. Deferred / Outstanding（不影响进入 plan）

| 项 | 类型 | 处理方式 |
|----|------|----------|
| 具体英文文案文本（Slogan、故事、技能项、项目卡、信条、台词） | Deferred → plan 阶段产出 | 按 Q5 Option A，于 `speckit.plan` 形成内容规格并在 GATE-3 审阅 |
| `.specify/memory/constitution.md` 补全（技术栈、质量门、部署策略正式条款） | 前置条件 | 进入 `speckit.plan` 前完成并确认（建议以 `speckit.constitution` 起草） |
| GitHub 仓库可见性/Pages 开关操作人与时间 | Deferred（运营事项） | 实现阶段 / GATE-6 前由负责人确认；SC-011 未完成时标记 blocked |
| 技能等级隐喻（香蕉刻度 vs 蟠桃刻度） | Outstanding（低影响，外观细节） | 默认保留“1–5 级香蕉刻度”（大猩猩主题），可在 GATE-3 评审时微调 |
| 具体排版/像素图形实现手法、文件拆分、任务分解 | Deferred（plan/任务层） | 属于 `speckit.plan` / `speckit.tasks` 范围 |

## 6. 完成报告结论

- 提问并回答数量：**5 / 5**（达到 clarify 配额上限）
- spec 路径：`.specify/specs/001-gorilla-programmer-site/spec.md`
- 质量清单：**16/16 → 16/16**，无回退、无未勾选项
- 建议：**GATE-2 人工确认通过后**，先补全 `constitution.md`，再进入 `speckit.plan`。无需在 plan 前重复 clarify；若 plan 阶段出现新歧义，按质量门规则回写 spec 后再推进。

## 7. 变更记录

| 日期 | 说明 |
|------|------|
| 2026-12-26 | clarify 阶段 5 题完成并回写 spec，生成本报告，GATE-2 待人工确认 |
