# release：发版与镜像同步

触发：版本号、changelog、tag、发版、镜像仓库同步、README 漂移修正。

## 步骤

1. 版本/changelog 与 README 中工具数、版本号核对，发现漂移即改 → **P9**。仓库无 README/changelog 时标注「本仓无此产物，不适用」并继续，不得空跑该步。
2. CI 全绿：`assets/ci-workflow.yml` 的 selftest / node-check / smoke / docs-check / drift-check 五个 job → **资产：CI yml**。
3. 双语键对齐校验（README + locale）；`docs-check` 不过不许发 → **P8**。
4. 镜像同步：只接受 bug-fix 类变更；记 `assets/SYNC-LOG.md`（源/目标 commit、证据）→ **资产：SYNC-LOG**。
5. 打 tag / 发布；不可逆动作（对外发布、强推）在此停下问一次 → **P5**。
6. 发布后复测，贴证据；自审两行 → **P6 / P1**。

## 完成判据

五个 CI job 全绿；SYNC-LOG 末行与 tag 对齐；不可逆动作已获确认。
