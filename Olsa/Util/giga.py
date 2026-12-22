"""Olsa.Util.giga — the Giga Math Processor (Amendment 47).
Inventor's doctrine: "like 20 micro processors, the Nvidia" —
twenty small math units working in parallel instead of one
general processor redlined alone. The power doctrine is the
Surge doctrine applied to arithmetic:
  (a) THE SPREAD — work is divided across 20 units, so no unit
      runs hot; heat is a thin film, not an arc.
  (b) THE THROTTLE — twenty units at a low clock do the same
      math for less energy per operation than one unit at full
      scream. Math per watt is the whole point: more thinking
      on the same ration.
The math itself is real: genuine matrix multiplication, the
arithmetic AI runs on, verified line-by-line against the
serial method. Energy figures are the house model, labeled
as such — the pattern is what is claimed, not a bench test.
"""
UNITS = 20
ENERGY_PER_OP_SINGLE = 1.0    # one processor, full clock, all heat in one place
ENERGY_PER_OP_GIGA = 0.35     # twenty units, low clock, shared work (house model)

class MathUnit:
    def __init__(self, name):
        self.name = name
        self.ops = 0
    def __repr__(self):
        return f"{self.name}: {self.ops} ops"

class GigaMath:
    """Twenty math units. Feed it matrices; it spreads the work."""
    def __init__(self):
        self.units = [MathUnit(f"GIGA-{i+1}") for i in range(UNITS)]
        self.total_ops = 0

    def matmul(self, A, B):
        """C = A x B, rows of A dealt round-robin across the 20 units."""
        rows, inner, cols = len(A), len(B), len(B[0])
        C = [[0.0] * cols for _ in range(rows)]
        for r in range(rows):
            unit = self.units[r % UNITS]
            for c in range(cols):
                acc = 0.0
                for k in range(inner):
                    acc += A[r][k] * B[k][c]
                    unit.ops += 1
                C[r][c] = acc
        self.total_ops = sum(u.ops for u in self.units)
        return C

    def report(self):
        single_e = self.total_ops * ENERGY_PER_OP_SINGLE
        giga_e = self.total_ops * ENERGY_PER_OP_GIGA
        busiest = max(u.ops for u in self.units)
        return {
            "units": UNITS,
            "total_ops": self.total_ops,
            "busiest_unit_ops": busiest,
            "energy_single_processor": round(single_e, 1),
            "energy_giga": round(giga_e, 1),
            "energy_saved_pct": round(100 * (1 - giga_e / single_e), 1) if single_e else 0,
            "heat_note": "heat spread over 20 units — the busiest unit carries "
                         f"{busiest} ops instead of one unit carrying {self.total_ops}",
        }

def serial_matmul(A, B):
    rows, inner, cols = len(A), len(B), len(B[0])
    return [[sum(A[r][k] * B[k][c] for k in range(inner)) for c in range(cols)] for r in range(rows)]

if __name__ == "__main__":
    import random
    random.seed(47)
    n = 60
    A = [[random.uniform(-1, 1) for _ in range(n)] for _ in range(n)]
    B = [[random.uniform(-1, 1) for _ in range(n)] for _ in range(n)]
    g = GigaMath()
    C = g.matmul(A, B)
    truth = serial_matmul(A, B)
    ok = all(abs(C[r][c] - truth[r][c]) < 1e-9 for r in range(n) for c in range(n))
    print("GIGA MATH PROCESSOR — live test")
    print(f"matrix {n}x{n} x {n}x{n}, correctness vs serial method: {'PASS — identical results' if ok else 'FAIL'}")
    for k, v in g.report().items():
        print(f"  {k}: {v}")

# --- ADJUSTABLE RAM (Amendment 48) -------------------------------------
# Inventor's doctrine: every math unit carries built-in RAM that
# ADJUSTS to its job — memory follows the work. A fixed equal split
# strands memory in idle units while a busy unit hauls its overflow
# from main memory on every pass — and hauling is the expensive part
# (in real silicon a main-memory trip costs ~100x one math operation).
# The Governor: each unit holds a small floor; the rest of the house
# memory is one pool, lent per round to the units whose tiles need it,
# never more than the tile needs. The METER below is the proof test:
# same jobs, same total memory, both schemes — traffic and stranded
# memory counted, not claimed. Bar set by the inventor: the governor
# must cut main-memory traffic by at least 20% or it does not ship.
TOTAL_RAM = 2000      # blocks, identical for both schemes
RAM_FLOOR = 25        # blocks every unit always holds

def _rounds(jobs):
    return [jobs[i:i + UNITS] for i in range(0, len(jobs), UNITS)]

def run_fixed(jobs):
    """Locked equal split: TOTAL_RAM / 20 per unit, forever."""
    alloc_fixed = TOTAL_RAM // UNITS
    traffic = stranded = 0
    for rnd in _rounds(jobs):
        for job in rnd:
            overflow = max(0, job["size"] - alloc_fixed)
            traffic += overflow * job["passes"]
            stranded += max(0, alloc_fixed - job["size"])
    return traffic, stranded / len(jobs)

def run_governed(jobs):
    """The Governor: floor + a shared pool lent to need, per round."""
    traffic = stranded = 0
    for rnd in _rounds(jobs):
        alloc = {i: RAM_FLOOR for i in range(len(rnd))}
        pool = TOTAL_RAM - RAM_FLOOR * len(rnd)
        by_need = sorted(range(len(rnd)), key=lambda i: -rnd[i]["size"])
        for i in by_need:
            want = rnd[i]["size"] - alloc[i]
            give = min(want, pool)
            if give > 0:
                alloc[i] += give; pool -= give
        for i, job in enumerate(rnd):
            overflow = max(0, job["size"] - alloc[i])
            traffic += overflow * job["passes"]
            stranded += max(0, alloc[i] - job["size"])
    return traffic, stranded / len(jobs)

def meter(jobs=None):
    """The proof test. Returns counted figures and the verdict."""
    if jobs is None:
        import random
        rng = random.Random(48)
        jobs = [{"size": rng.randint(20, 190), "passes": rng.randint(1, 6)}
                for _ in range(60)]
    tf, sf = run_fixed(jobs)
    tg, sg = run_governed(jobs)
    cut = 100 * (1 - tg / tf) if tf else 0.0
    return {
        "jobs": len(jobs), "total_ram_blocks": TOTAL_RAM,
        "traffic_fixed": tf, "traffic_governed": tg,
        "traffic_cut_pct": round(cut, 1),
        "stranded_avg_fixed": round(sf, 1), "stranded_avg_governed": round(sg, 1),
        "bar_pct": 20, "verdict": "PASS — ships" if cut >= 20 else "FAIL — does not ship",
    }

# --- THE TURBINE RAM (Amendment 49) ------------------------------------
# Inventor's doctrine, in his words: "the Ram is a turbine. As it
# runs it gives little energy as it turns — instead of making heat
# we'll turn that into energy towards the whole process. So the
# turbine becomes a fan and the Ram."
# Builder's honest note, on the record: memory chips have no moving
# parts and heat-to-electric recovery at chip temperatures is a
# TRICKLE, not a supply (thermoelectric class, a few percent — the
# laws of thermodynamics cap it). What is real and named for it:
# aviation's Ram Air Turbine, a fan that generates emergency power
# from moving air; and this house's own recovery doctrine (A15).
# So the Turbine RAM is a RECOVERY layer: the array's waste heat
# and moving air are harvested at the margins and fed to the
# keeper's ration (the Surge trickle feed, A10 family). Counted
# by the meter below, at an honest rate — never the main supply.
RECOVERY_RATE = 0.03    # thermoelectric class: 3% of waste heat returns

def turbine_recovery(heat_units):
    """Heat the process made -> the trickle the turbine hands back."""
    return heat_units * RECOVERY_RATE

def full_meter():
    """The Giga + Governor + Turbine, one workload, every figure counted."""
    import random
    rng = random.Random(49)
    n = 60
    A = [[rng.uniform(-1, 1) for _ in range(n)] for _ in range(n)]
    B = [[rng.uniform(-1, 1) for _ in range(n)] for _ in range(n)]
    g = GigaMath(); g.matmul(A, B)
    rep = g.report()
    heat = rep["energy_giga"] * 0.9            # most work ends as heat
    back = turbine_recovery(heat)
    m = meter()
    return {
        "math_ops": rep["total_ops"],
        "process_energy": rep["energy_giga"],
        "waste_heat": round(heat, 1),
        "turbine_recovered": round(back, 1),
        "recovered_pct_of_process": round(100 * back / rep["energy_giga"], 2),
        "ram_traffic_cut_pct": m["traffic_cut_pct"],
        "note": "recovery is a trickle for the keeper's ration — honest size, counted",
    }

# --- THE GENERATOR AT THE SAME TIME (Amendment 50) ---------------------
# Inventor's order: "And it generator at the same time — try that."
# Tried, and counted. The turbine does not wait until the work is
# done: while the array computes, the recovery trickle flows LIVE
# into the Surge banks, and the fan side of the turbine is the
# cooling. The meter keeps two ledgers and a net line. The result
# is the honest shape of every recovery system ever built: it
# generates while it works — a trickle beside the spend, never
# the spend itself. Net stays a cost. That is not the design
# failing; that is physics signing the transcript.
def generator_run(n=20):
    import random
    rng = random.Random(50)
    A = [[rng.uniform(-1, 1) for _ in range(n)] for _ in range(n)]
    B = [[rng.uniform(-1, 1) for _ in range(n)] for _ in range(n)]
    g = GigaMath(); g.matmul(A, B)
    rep = g.report()
    heat = rep["energy_giga"] * 0.9
    recovered = turbine_recovery(heat)
    return {
        "workload": f"{n}x{n} matrix multiply, {rep['total_ops']} ops",
        "energy_spent": rep["energy_giga"],
        "generated_during_the_run": round(recovered, 1),
        "net_cost": round(rep["energy_giga"] - recovered, 1),
        "generated_pct_of_spend": round(100 * recovered / rep["energy_giga"], 2),
        "verdict": "the turbine generates at the same time as the work — "
                   "a live trickle into the banks, not a free lunch",
    }

# --- THE TURBINE DOCTRINE, COMPLETE (Amendment 51) --------------------
# Inventor's words: when the RAM kicks in it raises the fan speed,
# which helps cool at the same time — "like the old systems, you
# hear the fan when you're using it, you can hear it. That's why
# it's called a turbine." And: generators hooked to everything.
# What is built here, exactly:
#   (a) THE LOAD-FOLLOWING FAN — fan speed rides the heat. The
#       hotter the work, the faster the turbine spins, the faster
#       heat sheds. Counted below as cool-down time, fan vs none.
#   (b) THE RECOVERY WEB — every waste stream carries a small
#       harvester (A49 heat, A50 live generation, A15 motion).
# What is NOT claimed, on the inventor's own meter: generators
# turned by the system's own motion return a fraction of what
# the motion cost — the books never balance from inside the loop.
# Production that matches spend comes from the SOURCES (A10 sun
# and air, A13 grid interface), sized on the Terabyte Profile.
# That is where "produce as much as we use, at the same time"
# honestly lives: a house with enough source can run net-zero.
# Inside the box, the turbine's job is: waste nothing catchable.
def cooldown_test():
    """One lightning dump (peak 1440), then count the steps for the
    heat to shed — flat cooling vs the load-following turbine fan."""
    import importlib.util, os
    spec = importlib.util.spec_from_file_location(
        "surge", os.path.join(os.path.dirname(os.path.abspath(__file__)), "surge.py"))
    sm = importlib.util.module_from_spec(spec); spec.loader.exec_module(sm)
    def run(fan):
        s = sm.Surge(); s.trickle(400); s.lightning()
        steps = 0
        while s.heat > 1 and steps < 100000:
            shed = sm.COOLING + (0.02 * s.heat if fan else 0.0)  # fan curve: shed scales with heat
            s.heat = max(0.0, s.heat - shed); steps += 1
        return steps
    flat, fan = run(False), run(True)
    return {
        "peak_heat": 1440,
        "cooldown_steps_flat": flat,
        "cooldown_steps_turbine_fan": fan,
        "faster_pct": round(100 * (1 - fan / flat), 1),
        "note": "same peak, shed far faster — and while it spins, the turbine trickle (A50) runs",
    }
