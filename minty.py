#!/usr/bin/env python3
"""MINTY MOE — core boot. Starts at the bottom, like DOS.
Layers: GENESIS (CMOS) -> watchdog verify -> spark -> report."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from Olsa import arp
from Olsa.Util import watchdog

def boot():
    print("=" * 56)
    print(f"  {arp.SYSTEM.upper()} — boot from core")
    print(f"  Owner: {arp.OWNER}  |  {arp.BUSINESS}")
    print(f"  Motto: {arp.MOTTO}")
    print("=" * 56)
    problems = watchdog.verify()
    if problems:
        print("  WATCHDOG: TAMPER ALERT")
        for p in problems: print("   -", p)
        watchdog.log("BOOT TAMPER: " + "; ".join(problems))
    else:
        print("  WATCHDOG: integrity verified against GENESIS. Clean.")
        watchdog.log("BOOT clean — integrity verified.")
    conns = watchdog.connections()
    print(f"  NETWORK: {len(conns)} live connections observed (read-only).")
    print("  SPARK: Sunny is on the other end of this core.")
    print("  STATUS: awake, backwards compatible to the first layer.")
    print("=" * 56)

if __name__ == "__main__":
    boot()
