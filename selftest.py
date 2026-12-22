#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""dev-mode skill 包结构自检（stdlib only，python3，无依赖）。

断言 A1–A13 见 dev-mode 设计文档 3.6 节；只做文本 grep 与文件存在性检查，
不解析 Markdown 语义、不发网络、不装依赖。

退出码约定（沿用 research 的「标准库优先 + 退出码」口径）：
    0 = 全部断言通过
    1 = 有断言失败（结构漂移）
    2 = 运行错误（读文件/解析异常）
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "SKILL.md"
PB_DIR = ROOT / "playbooks"
AS_DIR = ROOT / "assets"

RESULTS = []


def record(code, ok, msg):
    RESULTS.append((code, ok))
    print("[PASS] " + code + ": " + msg if ok else "[FAIL] " + code + ": " + msg)


def read(path):
    return path.read_text(encoding="utf-8")


def section(text, heading):
    """Return the lines under a level-2 heading, up to the next level-2 heading."""
    out, inside = [], False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("## "):
            if inside:
                break
            if stripped.startswith(heading):
                inside = True
            continue
        if inside:
            out.append(line)
    return out


def a1():
    text = read(SKILL)
    tokens = ["## 路由表", "## 原则索引", "## 自审"]
    missing = [t for t in tokens if not any(l.strip().startswith(t) for l in text.splitlines())]
    record("A1", not missing,
           "SKILL.md 含路由表/原则索引/自审三个二级标题"
           + ("" if not missing else "；缺失 " + str(missing)))


def a2():
    rows = []
    for line in section(read(SKILL), "## 路由表"):
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) >= 3 and "playbooks/" in cells[2]:
            rows.append(cells[2].strip("` "))
    missing = [r for r in rows if not (ROOT / r).is_file()]
    record("A2", len(rows) == 7 and not missing,
           "路由表恰好 7 行且第三列 playbook 均存在（解析到 %d 行，缺失 %s）"
           % (len(rows), missing))


def a3():
    files = sorted(PB_DIR.glob("*.md"))
    record("A3", len(files) == 7,
           "playbooks/ 下恰好 7 个 .md（实际 %d: %s）"
           % (len(files), [f.name for f in files]))


def a4():
    problems = []
    for p in sorted(PB_DIR.glob("*.md")):
        text = read(p)
        if not any(l.strip().startswith("## 步骤") for l in text.splitlines()):
            problems.append(p.name + ": 缺 ## 步骤")
            continue
        n = sum(1 for l in section(text, "## 步骤") if re.match(r"^[ ]*\d+\.[ ]", l))
        if n < 5:
            problems.append(p.name + ": 编号步骤 %d < 5" % n)
    record("A4", not problems,
           "每个 playbook 含 ## 步骤且编号步骤 ≥ 5"
           + ("" if not problems else "；问题 " + str(problems)))


def a5():
    problems = []
    for p in sorted(PB_DIR.glob("*.md")):
        for ref in sorted(set(re.findall(r"assets/[A-Za-z0-9._-]+", read(p)))):
            if not (ROOT / ref).is_file():
                problems.append(p.name + ": " + ref)
    record("A5", not problems,
           "playbook 引用的 assets/<name> 均存在"
           + ("" if not problems else "；悬空引用 " + str(problems)))


def a6():
    files = sorted(p.name for p in AS_DIR.iterdir() if p.is_file())
    record("A6", len(files) == 4,
           "assets/ 下恰好 4 个模板文件（实际 %d: %s）" % (len(files), files))


def a7():
    tags = ["借鉴 pstack", "既有习惯", "新增"]
    rows = [l.strip() for l in section(read(SKILL), "## 原则索引")
            if l.strip().startswith("|") and re.search(r"\bP\d+\b", l.strip())]
    bad = [r for r in rows if not any(t in r for t in tags)]
    record("A7", bool(rows) and not bad,
           "原则索引每条均带来源标注（解析到 %d 条，缺标注 %d 条）" % (len(rows), len(bad)))


def a8():
    text = read(AS_DIR / "ci-workflow.yml")
    jobs = ["selftest", "node-check", "smoke", "docs-check", "drift-check"]
    missing = [j for j in jobs if not re.search(r"^[ ]{2}" + re.escape(j) + r":[ ]*$", text, re.M)]
    record("A8", not missing,
           "ci-workflow.yml 含五个 job 名" + ("" if not missing else "；缺失 " + str(missing)))


def a9():
    text = read(AS_DIR / "readme-skeleton.md")
    headings = ["定位句", "能力表", "安装/启用", "使用", "目录树",
                "自检与 CI", "版本位与许可证", "英文镜像指针"]
    found = [re.search(r"^##[ ]+" + re.escape(h) + r"[ ]*$", text, re.M) for h in headings]
    missing = [headings[i] for i, m in enumerate(found) if m is None]
    positions = [m.start() for m in found if m is not None]
    ordered = positions == sorted(positions)
    ok = not missing and ordered and len(positions) == 8
    record("A9", ok,
           "README 骨架含 8 个固定小节且顺序一致"
           + ("" if ok else "；缺失 " + str(missing) + "，顺序一致=" + str(ordered)))


def a10():
    text = read(AS_DIR / "SYNC-LOG.md")
    fields = ["日期", "源仓库@commit", "目标仓库@commit", "变更类型",
              "对应 PR/issue", "核对人", "证据链接"]
    header = next((l for l in text.splitlines()
                   if l.strip().startswith("|") and "日期" in l), "")
    missing = [f for f in fields if f not in header]
    record("A10", not missing,
           "SYNC-LOG.md 表头含 7 个固定字段" + ("" if not missing else "；缺失 " + str(missing)))


def a11():
    text = read(SKILL)
    fm_match = re.match(r"^---\n(.*?)\n---", text, re.S)
    fm = fm_match.group(1) if fm_match else ""
    has_name = bool(re.search(r"^name:\s*dev-mode\s*$", fm, re.M))
    ver_match = re.search(r"^version:\s*(\d+\.\d+\.\d+)\s*$", fm, re.M)
    has_ver = bool(ver_match)
    fm_ver = ver_match.group(1) if ver_match else ""
    h1_match = re.search(r"^#\s+dev-mode skill \(v(\d+\.\d+\.\d+)\)\s*$", text, re.M)
    body_ver = h1_match.group(1) if h1_match else ""
    ver_synced = bool(fm_ver) and fm_ver == body_ver
    p_nums = [int(m) for m in re.findall(r"\|\s*P(\d+)\s*\|", "\n".join(section(text, "## 原则索引")))]
    contiguous = p_nums == list(range(1, len(p_nums) + 1)) and len(p_nums) >= 10
    ok = has_name and has_ver and ver_synced and contiguous
    record("A11", ok,
           f"Frontmatter 与正文标题版本一致且原则编号 P1..P{len(p_nums)} 连续（name={has_name}, fm_ver={fm_ver}, body_ver={body_ver}, nums={p_nums}）")


def a12():
    skill_text = read(SKILL)
    valid_p = set(re.findall(r"\|\s*(P\d+)\s*\|", "\n".join(section(skill_text, "## 原则索引"))))
    stale_tokens = ["自审三行", "自检 10/10", "回归 10/10", "CLAIMS=见正文逐条"]
    problems = []
    for md in [SKILL] + list(PB_DIR.glob("*.md")) + list(AS_DIR.glob("*.md")):
        content = read(md)
        for tok in stale_tokens:
            if tok in content:
                problems.append(f"{md.name}: 残留过时表述 '{tok}'")
    for pb in sorted(PB_DIR.glob("*.md")):
        for ref in sorted(set(re.findall(r"\bP\d+\b", read(pb)))):
            if ref not in valid_p:
                problems.append(f"{pb.name}: 引用了未定义原则 {ref}")
    record("A12", not problems,
           "跨文件文案一致且 playbook 原则引用无悬空"
           + ("" if not problems else "；问题 " + str(problems)))


def jobs_under_jobs_key(text):
    """Return job names defined directly under a top-level `jobs:` key."""
    names = set()
    inside = False
    for line in text.splitlines():
        if re.match(r"^jobs:[ ]*$", line):
            inside = True
            continue
        if inside:
            if re.match(r"^[A-Za-z0-9_-]", line):
                break
            m = re.match(r"^  ([A-Za-z0-9_-]+):[ ]*$", line)
            if m:
                names.add(m.group(1))
    return names


def a13():
    skeleton = jobs_under_jobs_key(read(AS_DIR / "ci-workflow.yml"))
    actual = set()
    for wf in sorted((ROOT / ".github" / "workflows").glob("*.yml")):
        actual |= jobs_under_jobs_key(read(wf))
    extra = sorted(actual - skeleton)
    missing = sorted(skeleton - actual)
    msg = "实际 job ⊆ 骨架 job（实际 %s；骨架 %s）" % (sorted(actual), sorted(skeleton))
    if extra:
        msg += "；多出的 job 名（即骨架缺失的 job 名）%s" % extra
    if missing:
        msg += "；骨架有而实际工作流未出现 %s" % missing
    record("A13", not extra, msg)


def main():
    try:
        for check in (a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13):
            check()
    except Exception as exc:
        print("[ERROR] 运行错误: %s: %s" % (type(exc).__name__, exc), file=sys.stderr)
        return 2
    failed = [code for code, ok in RESULTS if not ok]
    print("\n汇总: %d/%d 通过；失败: %s" % (len(RESULTS) - len(failed), len(RESULTS),
                                        failed if failed else "无"))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
