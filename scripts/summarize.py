#!/usr/bin/env python3
"""Turn a HelixTest JSON report into a short step summary.

The report is evidence of HTTP checks. It is not GA4GH certification.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path


def load_report(path: Path) -> dict | None:
    raw = path.read_text(encoding="utf-8", errors="replace")
    start = raw.find("{")
    if start < 0:
        return None
    try:
        data = json.loads(raw[start:])
    except json.JSONDecodeError:
        return None
    if not isinstance(data, dict):
        return None
    return data


def summarize(data: dict | None) -> str:
    lines = ["## HelixTest", ""]
    if data is None:
        lines.append("The step did not write a JSON report.")
        return "\n".join(lines) + "\n"

    passed = failed = skipped = 0
    failed_names: list[str] = []
    for service in data.get("services") or []:
        if not isinstance(service, dict):
            continue
        service_name = str(service.get("service") or service.get("name") or "service")
        for test in service.get("tests") or []:
            if not isinstance(test, dict):
                continue
            status = str(test.get("status") or "").lower()
            if status == "pass":
                passed += 1
            elif status == "fail":
                failed += 1
                failed_names.append(f"{service_name}: {test.get('name') or 'unnamed'}")
            elif status == "skip":
                skipped += 1

    lines.append(f"Passed {passed}. Failed {failed}. Skipped {skipped}.")
    lines.append("")
    lines.append(
        "A failed case is a technical check against the service URL. "
        "It is not GA4GH certification, and this action did not start a server."
    )
    if failed_names:
        lines.append("")
        lines.append("Failed cases:")
        for name in failed_names[:12]:
            lines.append(f"- {name}")
        extra = len(failed_names) - 12
        if extra > 0:
            lines.append(f"- {extra} more")
    skipped_services = data.get("skipped_services") or []
    if skipped_services:
        lines.append("")
        lines.append(
            "Skipped services: " + ", ".join(str(item) for item in skipped_services)
        )
    return "\n".join(lines) + "\n"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: summarize.py REPORT.json", file=sys.stderr)
        return 2
    text = summarize(load_report(Path(argv[1])))
    sys.stdout.write(text)
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as handle:
            handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
