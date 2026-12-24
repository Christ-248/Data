#!/usr/bin/env python3
"""Verify staged files listed in SHA256SUMS.txt. Run from any working directory."""
from pathlib import Path
import hashlib
import sys

root = Path(__file__).resolve().parent
failures = []
checked = 0
for line in (root / "SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    expected, relative = line.split("  ", 1)
    path = root / relative
    if not path.is_file():
        failures.append(f"MISSING: {relative}")
        continue
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != expected:
        failures.append(f"HASH MISMATCH: {relative}")
    checked += 1
if failures:
    print("\n".join(failures))
    print(f"FAIL: {len(failures)} problem(s); {checked} file(s) checked.")
    sys.exit(1)
print(f"PASS: {checked} files verified against SHA256SUMS.txt")
