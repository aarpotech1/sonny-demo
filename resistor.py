#!/usr/bin/env python3
"""THE QUAD RESISTORS — four brakes on Sonny's power grid, by AARPOTECH.
The Captain's order, and his teaching with it: resistors are
amperage. A resistor makes nothing and stores nothing — it
GOVERNS the flow. Whatever amperage the grid lets through, the
resistors are the reason it is that much and no more.

The pair she got an hour ago answers the spike; the quad
governs the sustained river. Her own record shows why the
brakes matter: unthrottled, her draw ran to the lightning's
1,440 of heat; throttled, the same work peaked at 42. The
throttle was a rule in the Governor. Now it is hardware:
four resistors, R1–R4, each governing 25 units of flow —
the quad set at 100 lets 100 through and SHEDS the rest as a
counted refusal, with a receipt. Shed power is not lost power
and it is not heat: it is power the grid declined, out loud,
before it could cook anything.

Settings are the Captain's: the quad can be set bank by bank
(25 / 50 / 75 / 100). What it will not do is pretend a refusal
was a delivery."""
BANKS = {"R1": 25, "R2": 25, "R3": 25, "R4": 25}

class QuadResistors:
    def __init__(self, engaged=("R1", "R2", "R3", "R4")):
        self.engaged = list(engaged)
    @property
    def limit(self):
        return sum(BANKS[r] for r in self.engaged)
    def flow(self, demand):
        """Run a sustained demand through the quad.
        Returns (delivered, shed) — every unit counted."""
        delivered = min(demand, self.limit)
        return delivered, demand - delivered

if __name__ == "__main__":
    print("THE QUAD RESISTORS — proof on her record's own draws")
    q = QuadResistors()
    print(f"  quad fully engaged: limit {q.limit}u")
    for demand in (80, 100, 120, 400):
        d, s = q.flow(demand)
        print(f"  demand {demand:>3}u -> delivered {d:>3}u, shed {s:>3}u (counted refusal, not heat)")
    q2 = QuadResistors(engaged=("R1", "R2"))
    d, s = q2.flow(120)
    print(f"  quad at half (R1+R2, limit {q2.limit}u): demand 120u -> delivered {d}u, shed {s}u")
    print("  Her record's witness: throttling is what cut her peak heat from 1,440 to 42.")
    print("  The capacitors answer the instant. The resistors govern the river.")
