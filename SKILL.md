---
name: dev-mode
version: 1.2.1
description: 个人开发纪律。任何涉及写代码、修 bug、发版、建仓库、科研实验、清理迁移残留的任务、以及只读查证/收集类任务（同样按快速通道声明）开始时必须先加载本 skill：先用复杂度闸门判定，简单任务走快速通道直接做，其余按路由表命中唯一 playbook 执行；结论按通道自审（首行结构化两行，防快照截断；快速通道一行声明分类）。完整通道首句须自证版本/GATE/ROUTE。适用于所有开发场景。
---
# dev-mode skill

个人开发纪律：每次会话都调用，入口一屏、路由唯一、结论必自审。风格不随项目/心情波动——"即时、看心情"是要消除的问题；已验证的好习惯（契约先行、证据带行号、双语文档、独立复算）被固化进流程。

## 路由表

### 快速通道（复杂度闸门）

进入下表路由前先过闸门：以下四问全部答"否"，直接做——跳过 playbook 与结构化两行自审，仅在结论首行保留一行「GATE=quick; CLAIMS=measured:<n>/inferred:<n>/guess:<n>」（`<n>` 为占位符，输出时替换为实际数字，0 也要写 0）；有一问答"是"则走下方正常路由。

1. 本次会话会新增或修改 ≥2 个文件的内容（含跨仓库）吗？（仅暂存/提交既有改动、纯重命名或移动不计）
2. 会发版或产生对外影响吗？
3. 边界或验收标准不清晰吗？
4. 会触碰不可逆操作（删数据、push/发布、改共享配置、删软链）吗？

- P5 在快速通道同样不可协商：一旦要动不可逆操作，停下问，问完再动。
- 做着做着超出任一闸门条件（文件数超了、要动了不可逆的东西），当场升级回下方路由表，不许"顺手继续"。
- 闸门存在的理由：纪律要与任务重量成比例；简单任务硬走完整仪式会被弃用，闸门逃逸比走仪式更伤纪律。

按触发特征自上而下匹配，**命中即停**，只读那一个 playbook；多命中取表中第一条。

| 任务类型 | 触发特征 | playbook |
|---|---|---|
| `dsh-plugin` | 改动涉及 `dsh.bundle.patch` / `cordis.patch.yml` / preset 的装载与生效（重启/热重载） / 插件页；preset 内部纯代码缺陷走 bug-fix | `playbooks/dsh-plugin.md` |
| `cleanup/migration` | 清理迁移残留：改历史路径/文档路径修正、删改软链、迁移解释器默认值、仓库搬迁善后；无"失败现象"却常被误判为 bug-fix，故在 bug-fix 之前判断 | `playbooks/cleanup-migration.md` |
| `bug-fix` | 已有失败现象：报错、测试挂、行为不符预期、用户报告"不对" | `playbooks/bug-fix.md` |
| `release` | 版本号、changelog、tag、发版、镜像仓库同步、文档一致性修正 | `playbooks/release.md` |
| `research-experiment` | 论文/实验/统计/图表/审稿/基金；或任务涉及 `research` 框架、`verify/` 复算 | `playbooks/research-experiment.md` |
| `new-project` | 从零起仓库、目录未定、无 CI、无 README | `playbooks/new-project.md` |

路由规则：
1. 命中即停，只读那一个 playbook，不要六个都读一遍。
2. 没命中任何一行 → 按 `new-project` 处理，并在 ROUTE 后标注"（推断）"。
3. 路由本身也要自审：命中的触发特征写进首行 ROUTE=<playbook名>[（推断）]。
4. 完整通道会话的第一条 assistant 文本回复——包括"我先加载 skill"类前导语，前导语并入自证行之后——必须以一行 `dev-mode loaded: v<版本> / GATE / ROUTE` 开头自证已加载；版本号取本文件 frontmatter 的 `version` 字面量，禁止写 v?/v—；否则自动加载无法从会话记录验证。
5. brief 与 playbook 冲突时 brief 优先，但被跳过的 playbook 步骤必须在自审或报告中显式列出（步骤名 + 理由），不许静默跳过；P5 不受本条影响——不可逆操作停下问的规则，brief 压不掉。
6. 任务 brief 预置的 GATE/ROUTE 不替代四问自评；worker 自跑四问后与预置一致时在 ROUTE 后标注「（brief 预置）」，不一致以自评为准并注明。

## 原则索引

每条原则一句话；来源标注即其出处。点不出原则的结论不许写进回报。

| # | 原则（一句话表述） | 来源 |
|---|---|---|
| P1 | 每条结论必须点名影响它的原则；点不出名的结论不许写进回报。 | 借鉴 pstack（self-audit） |
| P2 | 每个主张标注 `measured` / `inferred` / `guess`；实测数字附证据位置。 | 借鉴 pstack（claim labels） |
| P3 | 先复现、先写失败测试，再改；"能编译"不算验证，验真实产物。 | 借鉴 pstack（bug-fix playbook）+ 既有习惯（must_hit/must_not_hit） |
| P4 | 每次修复尝试换一个全新 subagent，避免被失败尝试锚定。 | 借鉴 pstack（fresh subagent） |
| P5 | 可逆动作直接做；不可逆动作停下问，问完再动。 | 借鉴 pstack（reversibility rule） |
| P6 | 证据要能复查：逐行核对、实测数字、可 grep 的固定日志标识。 | 既有习惯（行号证据）+ 借鉴 pstack |
| P7 | 契约先行：接口、字段、退出码、禁止项先写死，再写代码。 | 既有习惯（`research/CONTRACT.md`） |
| P8 | 文档双语、`README.zh/en` 与 `locale` 键值对齐，漂移即失败。 | 既有习惯（双语与键对齐） |
| P9 | 漂移检查脚本化，写进 CI；README 工具数/版本不许靠人眼记。 | 借鉴 pstack（scripted drift check）+ 既有习惯 |
| P10 | 报告先行 → 停 → 确认 → 最小改动 → 复测；不改没获准的范围。 | 既有习惯（P/M/H 分层评审） |

## 自审

自审前置到回报首行（会话快照会截断尾部，末尾自审不可见），且 send_message 报告与最终答复的首行都须携带（标题式开头不算）；完整通道两行不许省，快速通道仅一行：
- 第 1 行：`GATE=<full|quick>; ROUTE=<playbook名>[（推断）]; CLAIMS=measured:<n>/inferred:<n>/guess:<n>`；快速通道写 `GATE=quick; CLAIMS=…`（无 ROUTE）。
- 第 2 行：`P<编号>[, P<编号>...]`（受影响原则；至少一个，P1 要求点名；快速通道省略本行）。
- 三项内容的落位：路由依据并入 ROUTE；受影响原则保留为第 2 行；声明分类并入 CLAIMS 计数（逐条标，三段缺一不可）；`CLAIMS=见正文逐条` 仅限完整通道且正文确有逐条 measured/inferred/guess 标注时使用，快速通道必须写数值三元组，禁止自创其他形态。

不允许用"已验证"代替证据；不允许把 `guess` 写成 `measured`；不允许写未经清点估算的 CLAIMS 数字；点不出原则就删掉那句结论。
