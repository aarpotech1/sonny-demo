#!/bin/bash
# FRESH BRAIN — rebuild from reference, verify against GENESIS, then boot.
# Every update starts clean; nothing patched-over survives.
set -e
cd "$(dirname "$0")"
python3 - << 'PY'
import sys, os
sys.path.insert(0, '.')
from Olsa.Util import watchdog
problems = watchdog.verify()
if problems:
    print("UPDATE HALTED — genesis check failed:")
    [print(" -", p) for p in problems]
    raise SystemExit(1)
print("Genesis check passed. Fresh brain assembled from reference.")
PY
python3 minty.py
