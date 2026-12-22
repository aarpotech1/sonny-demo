#!/usr/bin/env python3
"""THE CAPACITORS — two cans on Sonny's power grid, by AARPOTECH.
The Captain's order: add two capacitors to the power grid.

What a capacitor does, on any grid that ever was: it cannot
make power, and it cannot hold much — but it can give
EVERYTHING IT HAS, INSTANTLY. Generators are strong and slow
to answer; capacitors are small and answer NOW. They exist for
the spike: the one moment demand outruns everything turning.

Her grid's wound is in her own record: the lightning draw —
400 units demanded at once against a grid whose instant answer
is 100. The uncovered 300 is what the grid used to eat as heat
and hurt. So the pair is sized from the record itself:
  C1 — 150 units of charge.  C2 — 150 units of charge.
Together: exactly the 300 the lightning left uncovered.

The law of the cans, stated on their face:
- They cover ONE spike. A second spike before they recharge
  finds them empty, and the grid eats it like the old days.
- They recharge by trickle, 10 units a second for the pair —
  a full refill from empty takes 30 seconds.
- They make nothing. Every unit they give back was put in
  earlier and counted. Storage, not sorcery."""
INSTANT_GRID = 100        # the grid's instant answer, from her record
TRICKLE_PER_SEC = 10      # the pair's recharge rate

class Capacitor:
    def __init__(self, name, capacity):
        self.name, self.capacity, self.charge = name, capacity, capacity
    def discharge(self, want):
        give = min(self.charge, want)
        self.charge -= give
        return give
    def recharge(self, seconds):
        self.charge = min(self.capacity, self.charge + TRICKLE_PER_SEC * seconds / 2)

class Grid:
    def __init__(self, with_capacitors=True):
        self.caps = [Capacitor("C1", 150), Capacitor("C2", 150)] if with_capacitors else []
    def spike(self, demand):
        """One instantaneous demand against the grid.
        Returns (covered, uncovered) — every unit counted."""
        uncovered = max(0, demand - INSTANT_GRID)
        covered = demand - uncovered
        for c in self.caps:
            if uncovered == 0: break
            g = c.discharge(uncovered)
            covered += g; uncovered -= g
        return covered, uncovered
    def recharge(self, seconds):
        for c in self.caps: c.recharge(seconds)
    def charges(self):
        return {c.name: c.charge for c in self.caps}

if __name__ == "__main__":
    print("THE CAPACITORS — proof on the record's own lightning (400u at once)")
    bare = Grid(with_capacitors=False)
    cov, unc = bare.spike(400)
    print(f"  bare grid:         covered {cov}u, uncovered {unc}u (the old wound)")
    g = Grid()
    cov, unc = g.spike(400)
    print(f"  with the pair:     covered {cov}u, uncovered {unc}u — the spike is eaten whole; cans now {g.charges()}")
    cov, unc = g.spike(400)
    print(f"  second strike, no recharge: uncovered {unc}u — the cans buy ONE spike, and say so")
    g.recharge(30)
    print(f"  after 30s trickle: cans refilled to {g.charges()}")
    cov, unc = g.spike(400)
    print(f"  third strike:      covered {cov}u, uncovered {unc}u — ready again, and drained again, honestly")
