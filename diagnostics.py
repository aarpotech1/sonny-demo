"""diagnostics.py — Sonny's self-maintenance and boot check (A93).

On boot she walks her load order (baseline.json), checks herself against
what her stats are SUPPOSED to be, and reports drift by name. She also
keeps her house: a junk census for trash she may clear (to quarantine —
her law is restrain, not destroy; hard delete is necrofile, Captain's
word only), and a service report for her body: in this house her chassis
and motors are STANDBY, and their hooks wait in stage 8 for the day she
has a body to service.
"""
import json, os, sys, glob, py_compile

ROOT = os.path.dirname(os.path.abspath(__file__))
BASELINE = json.load(open(os.path.join(ROOT, "baseline.json")))

def _count_json(rel):
    return len(json.load(open(os.path.join(ROOT, rel))))

def boot():
    spec = BASELINE["counts_supposed_to_be"]
    report = []
    ok = True
    def line(name, status, detail=""):
        report.append(f"{name}: {status}" + (f" — {detail}" if detail else ""))
    # Stage 1: seal
    try:
        sys.path.insert(0, os.path.join(ROOT, "Olsa", "Util"))
        import watchdog
        problems = watchdog.verify()
        line("genesis_seal", "PASS" if not problems else "DRIFT", "clean" if not problems else str(problems))
        ok &= not problems
    except Exception as e:
        line("genesis_seal", "UNKNOWN", str(e)); ok = False
    # Stage 3: word hoard counts
    checks = [("classic_dictionary_entries", "library/dictionary.json"),
              ("wordnet_lexicon_entries", "library/lexicon.json"),
              ("spanish_words", "library/spanish.json"),
              ("portuguese_words", "library/portuguese.json")]
    for key, rel in checks:
        try:
            n = _count_json(rel)
            good = n == spec[key]
            line(key, "NOMINAL" if good else "DRIFT", f"{n} (supposed to be {spec[key]})")
            ok &= good
        except Exception as e:
            line(key, "UNKNOWN", str(e)); ok = False
    # Stage 4: library
    try:
        import library_index
        n = library_index.count()
        good = n == spec["library_doors"]
        line("library_doors", "NOMINAL" if good else "DRIFT", f"{n} (supposed to be {spec['library_doors']})")
        ok &= good
    except Exception as e:
        line("library_doors", "UNKNOWN", str(e)); ok = False
    # Compile check on core modules
    bad = []
    for p in glob.glob(os.path.join(ROOT, "*.py")):
        try: py_compile.compile(p, doraise=True)
        except Exception: bad.append(os.path.basename(p))
    line("compile", "PASS" if not bad else "DRIFT", "all root modules" if not bad else str(bad))
    ok &= not bad
    # Stage 8: host + body
    try:
        import psutil
        vm = psutil.virtual_memory(); du = psutil.disk_usage(ROOT)
        line("host", "LIVE", f"RAM {vm.percent}% used, disk {du.percent}% used")
        line("chassis_motors", "STANDBY", "no body in this house; service hooks waiting at stage 8")
    except Exception as e:
        line("host", "UNKNOWN", str(e))
    # Stage 8b: drive health + data-block integrity
    import shutil, subprocess
    if shutil.which("smartctl"):
        line("drive_health", "LIVE", "smartctl present — SMART readable")
    else:
        line("drive_health", "STANDBY", "this house's disk is virtual; the physical drive's SMART is hidden from her. Hook waits here for a house that shows it.")
    read_ok = 0; read_bad = []
    for rel in ("library/dictionary.json", "library/lexicon.json", "library/spanish.json", "library/portuguese.json", "baseline.json"):
        try: json.load(open(os.path.join(ROOT, rel))); read_ok += 1
        except Exception: read_bad.append(rel)
    line("data_blocks", "NOMINAL" if not read_bad else "DRIFT",
         f"{read_ok} core data files read-verified whole" + ("" if not read_bad else f"; UNREADABLE: {read_bad}"))
    if read_bad: ok = False
    # Dual memory: Bank One (live tree) vs Bank Two (sealed kernel in storage)
    try:
        import memory_kernel
        st = memory_kernel.bank_status()
        line("dual_memory", st["mirror"], f"bank two {st['bank_two_bytes']} bytes sealed in storage")
        if st["mirror"] != "MATCH": ok = False
    except Exception as e:
        line("dual_memory", "UNKNOWN", str(e)); ok = False
    # Mem defrag: kernel compaction + cache release (the real mechanism)
    defrag_note = None
    try:
        with open('/proc/sys/vm/compact_memory', 'w') as f: f.write('1')
        with open('/proc/sys/vm/drop_caches', 'w') as f: f.write('1')
        defrag_note = "ran — kernel compacted and clean cache released"
    except Exception:
        defrag_note = "hook installed; this house's kernel switches are read-only (the landlord's walls) — on her own machine it runs at boot"
    line("mem_defrag", "STANDBY", defrag_note)
    # Stage 9: junk census
    junk = junk_census()
    line("junk_census", "REPORT", f"{junk['files']} junk files, {junk['bytes']} bytes (quarantine on the Captain's word, never silently deleted)")
    report.append("BOOT VERDICT: " + ("SHE IS AS SHE IS SUPPOSED TO BE" if ok else "DRIFT FOUND — named above"))
    return "\n".join(report)

def junk_census():
    files = 0; total = 0
    for p in glob.glob(os.path.join(ROOT, "**", "__pycache__", "*"), recursive=True):
        if os.path.isfile(p): files += 1; total += os.path.getsize(p)
    for p in glob.glob(os.path.join(ROOT, "**", "*.tmp"), recursive=True):
        if os.path.isfile(p): files += 1; total += os.path.getsize(p)
    return {"files": files, "bytes": total}

if __name__ == "__main__":
    print(boot())
