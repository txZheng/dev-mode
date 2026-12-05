# research-experiment：科研与实验

触发：论文/实验/统计/图表/审稿/基金；或任务涉及 `research` 框架、`verify/` 复算。

## 步骤

1. 定契约：阶段 id、checks（编号/级别/证据等级）、limits ≥ 2、method；与 `research/CONTRACT.md` 同构 → **P7**。
2. 写 `examples/<id>/sample.md` + `expected.json`（must_hit / must_not_hit）→ **P3**。
3. 独立复算：用 `verify/` 体系重算关键数字，不复用被测路径的中间结果 → 既有习惯。
4. P/M/H 分层评审：**报告先行 → 停 → 确认 → 最小改动 → 复测**；未确认不改 → **P10**。
5. 逐行核对：引用编号、图表编号、单位、中英标点；证据带行号 → **P6**。
6. 自检四条（`list` / `show` / `run --json` / `selftest.py`），退出码写进回报 → **P9**。
7. 自审三行 + 逐条声明分类；统计判断、方法适配标 `guess` 或交人审 → **P1 / P2**。

## 完成判据

契约与样例齐备；关键数字有独立复算路径；未获准的改动为零。
