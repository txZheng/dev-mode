# dsh-plugin：DSH 插件改动

触发：改动涉及 `dsh.bundle.patch` / `cordis.patch.yml` / preset / 插件页 / 重启或热重载生效问题。

## 步骤

1. 判定两半是否都需要：只在该改时改 `dsh.bundle.patch`（自动装入 bundle 层）与 `cordis.patch.yml`（裸包名插入）；不需要的那一半不动。
2. 路径纪律：`file://` 用绝对 URL，空格与 `%` 百分号编码；`?v=N` 缓存键只在源码直连时有意义。
3. 生效口径写进 README：bundle patch 要重启；cordis watcher 改 yml 热重载；写错 presetId 的静默失败写明症状。
4. CI 加 `node --check` 与 smoke test，参考 `assets/ci-workflow.yml` 的 `node-check` / `smoke` job。
5. 公开插件保持双语 README + `locale/en.json` / `zh.json` 键对齐，写进 `docs-check` job。
6. 验真：贴实际跑过的命令、退出码与固定日志标识（如 `*-ENGAGED` / `*-SKIPPED`），标行号。

## 完成判据

语法、装载、热重载/重启口径三处均有命令与行号证据；未越界改动另一半。
