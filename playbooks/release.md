# release：发版与镜像同步

触发：版本号、changelog、tag、发版、镜像仓库同步、README 漂移修正。

## 步骤

1. 核对版本/changelog 与 README 中的工具数、版本号，发现漂移即改；无此产物则跳过。
2. 跑通本仓库实际 CI/门禁（对照 `assets/ci-workflow.yml` 与 `.github/workflows/*.yml`），不适用 job 跳过；两者 job 名集合不一致时先修齐。
3. 多语言项目核对双语 README 与 `locale` 键对齐（单语言内部仓库跳过）。
4. 镜像同步：只接受 bug-fix 类变更；记 `assets/SYNC-LOG.md`（源/目标 commit、证据）。
5. 不可逆动作（对外发布、打 tag、push、强推）获用户明确授权后执行；提交后贴 commit sha、tag、远端同步结果与门禁退出码。

## 完成判据

本仓库实际 CI/门禁全绿；若为镜像仓库，`SYNC-LOG` 末行与 tag 对齐；发布动作已获确认并附实测回执。
