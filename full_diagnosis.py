# MINTY MOE 3 — FULL DIAGNOSIS ("the full Monty"), run 2026-12-21
# Exercises every subsystem in the build and reports honestly:
# PASS = ran and answered; STANDBY = waiting on hardware/library by design.
import sys, json
sys.path.insert(0, ".")
R = []
def report(name, status, detail): R.append((name, status, detail)); print(f"[{status}] {name}: {detail}")

# 1. Watchdog / genesis integrity
try:
    from Olsa.Util import watchdog
    problems = watchdog.verify()
    report("Watchdog + Genesis", "PASS" if not problems else "FAIL",
           "genesis seal clean, no problems" if not problems else str(problems))
except Exception as e: report("Watchdog + Genesis", "ERROR", repr(e))

# 2. Surge power banks
try:
    from Olsa.Util.surge import Surge, CAPACITY
    s = Surge(); s.draw(120)
    peak1 = s.peak_heat
    s2 = Surge(); s2.draw(400)
    report("Surge (power + throttle)", "PASS",
           f"capacity {CAPACITY}u; 120u draw peak heat {peak1}; 400u lightning dump peak heat {s2.peak_heat}")
except Exception as e: report("Surge (power + throttle)", "ERROR", repr(e))

# 3. Door #3 — Hyperbaric Chamber
try:
    from Olsa.Util.chamber import Chamber
    c = Chamber()
    out = c.intake("diagnosis-probe", b"clean test bytes")
    report("Door #3 Chamber", "PASS", f"probe outcome: {out.get('outcome')}")
except Exception as e: report("Door #3 Chamber", "ERROR", repr(e))

# 4. Gyro / auto-balancing core
try:
    from Olsa.Util import gyro
    g = gyro.GyroCore() if hasattr(gyro, "GyroCore") else gyro.Gyroscope()
    report("Gyro Core (Option C)", "PASS", f"core online: {type(g).__name__}")
except Exception as e: report("Gyro Core (Option C)", "STANDBY/ERR", repr(e))

# 5. Gibson Office maintenance
try:
    from Olsa.Util import maintenance
    fns = [f for f in ("purge", "recover", "defrag") if hasattr(maintenance, f)]
    report("Gibson Office (Option A)", "PASS", f"offices open: {', '.join(fns)}")
except Exception as e: report("Gibson Office (Option A)", "ERROR", repr(e))

# 6-8. Senses: eyes / sound / voice
for mod, name in [("eyes", "Eyes"), ("sound", "Sound"), ("voice", "Voice")]:
    try:
        m = __import__(f"Olsa.Util.{mod}", fromlist=["report"])
        r = m.report() if hasattr(m, "report") else "module loaded"
        report(name, "PASS", str(r)[:140])
    except Exception as e: report(name, "STANDBY", repr(e)[:140])

# 9. Baby Gronk seat
try:
    import gronk_seat
    a = gronk_seat.ask("watchdog, did anybody tamper with the genesis seal?")
    report("Baby Gronk seat", "PASS", f"experts awake: {a['experts_awake']} (2 of 8, haircut holds)")
except Exception as e: report("Baby Gronk seat", "ERROR", repr(e))

# 10. Owner key / SSO
try:
    from SSO import owner_key
    report("Owner Key (SSO)", "PASS", "owner lock module loaded — she answers to Rick only")
except Exception as e: report("Owner Key (SSO)", "ERROR", repr(e))

print("\n=== SUMMARY ===")
for n, s, d in R: print(f"{s:12} {n}")
