#!/usr/bin/env python3
"""Mutation testing for TypeScript with Stryker, scoped to changed lines.

  tsmutate.py FILE.ts...           mutate lines changed against HEAD
  tsmutate.py --base REF FILE.ts   mutate lines changed against REF
  tsmutate.py --all FILE.ts        mutate every line

Each file is run from the nearest folder that has a stryker.config.json, whose
json reporter this reads. A mutant no test executes counts as a survivor.

Exit 0 no survivors; 1 survivors; 77 blocked (Stryker not installed, or tests
fail before mutation); 78 nothing to mutate.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from harness_lib import ROOT  # noqa: E402
from mutate import BLOCKED, NOTHING, changed_lines  # noqa: E402

CONFIG = "stryker.config.json"
SURVIVING = {"Survived": "the tests still pass", "NoCoverage": "no test executes it"}
SHOWN = 20
COLOR_RE = re.compile(r"\x1b\[[0-9;]*m")


def spans(lines: set[int]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for line in sorted(lines):
        if out and line == out[-1][1] + 1:
            out[-1] = (out[-1][0], line)
        else:
            out.append((line, line))
    return out


def reason(output: str) -> str:
    """Stryker's own error lines and the tests they name, without the stack trace."""
    lines = COLOR_RE.sub("", output).strip().splitlines()
    named = [line for line in lines if " ERROR " in line or line.startswith("\t")]
    return "\n".join(named[:12] or lines[-15:])


def package_of(root: Path, path: str) -> Path | None:
    for folder in (root / path).parents:
        if (folder / CONFIG).is_file():
            return folder
        if folder == root:
            break
    return None


def summarize(name: str, mutants: list[dict]) -> tuple[int, list[str]]:
    scored = [m for m in mutants if m["status"] in {"Killed", "Timeout", *SURVIVING}]
    if not scored:
        return NOTHING, [f"{name}: nothing to mutate on the selected lines"]
    alive = sorted((m for m in scored if m["status"] in SURVIVING), key=lambda m: m["location"]["start"]["line"])
    report = [f"{name}: {len(scored) - len(alive)}/{len(scored)} mutants killed"]
    for m in alive[:SHOWN]:
        replacement = " ".join(m.get("replacement", "").split())[:60]
        report.append(f"  survived  {name}:{m['location']['start']['line']}  {m['mutatorName']} -> {replacement!r}"
                      f"  -> {SURVIVING[m['status']]}")
    if len(alive) > SHOWN:
        report.append(f"  ... and {len(alive) - SHOWN} more in reports/mutation/mutation.json")
    return (1 if alive else 0), report


def run_package(root: Path, package: Path, targets: list[str]) -> tuple[int, list[str]]:
    binary = package / "node_modules/.bin/stryker"
    if not binary.is_file():
        return BLOCKED, [f"tsmutate: blocked: Stryker is not installed in {package.relative_to(root)}"]
    report = package / "reports/mutation/mutation.json"
    report.unlink(missing_ok=True)
    run = subprocess.run([str(binary), "run", "--mutate", ",".join(targets)], cwd=package,
                         capture_output=True, text=True)
    if run.returncode != 0 or not report.is_file():
        return BLOCKED, [f"tsmutate: blocked: Stryker did not finish\n{reason(run.stdout + run.stderr)}"]
    results = json.loads(report.read_text(encoding="utf-8"))["files"]
    codes, lines = [], []
    prefix = package.relative_to(root)
    for name, data in sorted(results.items()):
        code, text = summarize((prefix / name).as_posix(), data["mutants"])
        codes.append(code)
        lines += text
    for code in (1, 0):
        if code in codes:
            return code, lines
    return NOTHING, lines or ["tsmutate: nothing to mutate on the selected lines"]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--base", default="HEAD")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--root", type=Path, default=ROOT)
    args = ap.parse_args(argv)
    root = args.root.resolve()
    targets: dict[Path, list[str]] = {}
    for path in args.paths:
        package = package_of(root, path)
        if package is None:
            print(f"tsmutate: blocked: no {CONFIG} above {path}")
            return BLOCKED
        name = (root / path).relative_to(package).as_posix()
        lines = None if args.all else changed_lines(root, path, args.base)
        found = [name] if lines is None else [f"{name}:{first}-{last}" for first, last in spans(lines)]
        if found:
            targets.setdefault(package, []).extend(found)
    codes = []
    for package, names in targets.items():
        code, report = run_package(root, package, names)
        print("\n".join(report), flush=True)
        codes.append(code)
    for code in (1, BLOCKED, 0):
        if code in codes:
            return code
    if not codes:
        print("tsmutate: nothing to mutate on the changed lines")
    return NOTHING


if __name__ == "__main__":
    sys.exit(main())
