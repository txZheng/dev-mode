# new-project：从零起仓库

触发：从零起仓库、目录未定、无 CI、无 README。命中后只读本剧本。

## 步骤

1. 写 `CONTRACT.md`：范围、目录树、对外命令、退出码、禁止项先写死 → **P7**。
2. 复制 `assets/readme-skeleton.md` 为 `README.md` + `README.zh.md`，填定位句与能力表（按 8 节固定顺序）→ **资产：README 骨架**。
3. 复制 `assets/ci-workflow.yml` 到 `.github/workflows/`，保留五个 job（selftest / node-check / smoke / docs-check / drift-check）→ **资产：CI yml**。
4. 建 `examples/`：至少一份带问题样例 + `expected.json`（must_hit / must_not_hit）→ **P3**。
5. 写 `selftest.py`（结构断言 A1–A13），本地跑通并贴固定日志标识与退出码 → **P6 / P9**。
6. 自审两行 + 逐条声明分类 → **P1 / P2**。

## 完成判据

`python3 selftest.py` 退出码 0；五个 CI job 名可 grep；双语 README 键对齐。
