# dsh-plugin：DSH 插件改动

触发：改动涉及 `dsh.bundle.patch` / `cordis.patch.yml` / preset / 插件页 / 重启或热重载生效问题。本包不是插件形态；这里是"改别人插件"的纪律。

## 步骤

1. 判定两半是否都需要：只在该改时改 `dsh.bundle.patch`（自动装入 bundle 层）与 `cordis.patch.yml`（裸包名插入）；不需要的那一半不动 → **P5**。
2. 路径纪律：`file://` 用绝对 URL，空格与 `%` 百分号编码；`?v=N` 缓存键只在源码直连时有意义。
3. 生效口径写进 README：bundle patch 要重启；cordis watcher 改 yml 热重载；写错 presetId 的静默失败写明症状 → **P8**。
4. CI 加 `node --check` 与 smoke test，见 `assets/ci-workflow.yml` 的 `node-check` / `smoke` job → **资产：CI yml**。
5. 双语 README + `locale/en.json` / `zh.json` 键对齐，写进 `docs-check` job → **P8 / P9**。
6. 证据：贴实际跑过的命令与固定日志标识（`*-ENGAGED` / `*-SKIPPED` 之类），标行号 → **P6**。
7. 自审三行 + 逐条声明分类；"是否该改 Host/Client"这类判断标 `inferred` → **P1 / P2 / P5**。

## 完成判据

语法、装载、热重载/重启口径三处均有命令与行号证据；未越界改动另一半。
