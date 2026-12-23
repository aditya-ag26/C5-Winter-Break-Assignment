"""Score the assignment. Given: do not edit.

Run: python -m scripts.grade
The same command is used for grading.
    TODO 1 to 10 tests   80   (8 each)
    End to end tests      5
    RUN_REPORT.md         5   (CODE checks of: python -m scripts.run_scenario)
    DESIGN.md            10   (marked by hand)
"""

import re

import hashlib
import json
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TASKS = [
    ("test_task01_tokens", "TODO 1  sign-in tokens (Redis)", 8),
    ("test_task02_chat_list", "TODO 2  chat list (Redis sorted set)", 8),
    ("test_task03_checkpointer", "TODO 3  checkpointer with TTL", 8),
    ("test_task04_trim", "TODO 4  trimming", 8),
    ("test_task05_summarise", "TODO 5  summary node", 8),
    ("test_task06_store", "TODO 6  PostgresStore with TTL", 8),
    ("test_task07_memories", "TODO 7  load and delete memories", 8),
    ("test_task08_tools", "TODO 8  memory tools", 8),
    ("test_task09_graph", "TODO 9  prompt and compile", 8),
    ("test_task10_forget", "TODO 10 forget me + read-back", 8),
    ("test_zz_end_to_end", "End to end: the whole system", 5),
]


def fingerprint(text: str) -> str:
    """Hash of a file's GIVEN part: the code inside TODO blocks and all whitespace are ignored."""
    kept, inside = [], False
    for line in text.splitlines():
        if "---- your code: TODO" in line:
            inside = True
        elif "---- end of TODO" in line:
            inside = False
        elif not inside:
            kept.append("".join(line.split()))
    return hashlib.sha256("".join(kept).encode()).hexdigest()


def given_files_changed() -> list[str]:
    """Given files (or given parts of TODO files) that differ from tests/manifest.json."""
    manifest = json.loads((ROOT / "tests" / "manifest.json").read_text(encoding="utf-8"))
    changed = []
    for name, digest in manifest.items():
        path = ROOT / name
        if not path.exists() or fingerprint(path.read_text(encoding="utf-8")) != digest:
            changed.append(name)
    return changed


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        report = Path(tmp) / "report.xml"
        subprocess.run([sys.executable, "-m", "pytest", "-q", "--tb=line", f"--junitxml={report}"], cwd=ROOT)
        results: dict[str, list[bool]] = {}
        for case in ET.parse(report).getroot().iter("testcase"):
            module = case.get("classname", "").split(".")[-1]
            passed = not any(child.tag in ("failure", "error", "skipped") for child in case)
            results.setdefault(module, []).append(passed)

    print("\n" + "=" * 62 + "\nELF DESK SCORE\n" + "=" * 62)
    total = 0.0
    for module, label, points in TASKS:
        runs = results.get(module, [])
        got = points * sum(runs) / len(runs) if runs else 0.0
        total += got
        print(f"{label:<40} {sum(runs)}/{len(runs) or '?'} tests   {got:4.1f} / {points}")
    report = ROOT / "RUN_REPORT.md"
    text = report.read_text(encoding="utf-8") if report.exists() else ""
    code = re.search(r"CODE CHECKS: (\d+)/(\d+)", text)
    model = re.search(r"MODEL CHECKS: (\d+)/(\d+)", text)
    if code and int(code.group(2)) >= 10:
        got = 5 * int(code.group(1)) / int(code.group(2))
        total += got
        print(f"{'RUN_REPORT.md (CODE checks)':<40} {code.group(1)}/{code.group(2)} checks  {got:4.1f} / 5")
        print(f"{'RUN_REPORT.md (MODEL checks, feedback)':<40} {model.group(1)}/{model.group(2)} checks     -")
    else:
        print(f"{'RUN_REPORT.md (CODE checks)':<40} missing or --keep run   0.0 / 5")
        print("   -> run: python -m scripts.run_scenario   (without --keep)")
    print(f"{'DESIGN.md (marked by hand)':<40} {'':11}  ?   / 10")
    print("-" * 62 + f"\n{'TOTAL BEFORE DESIGN.md':<40} {'':11}{total:5.1f} / 90")

    changed = given_files_changed()
    if changed:
        print("\nWARNING: code outside the TODO blocks was changed in these files.")
        print("Undo those changes (only write between the TODO markers), or the score is not valid:")
        for name in changed:
            print("   -", name)


if __name__ == "__main__":
    main()
