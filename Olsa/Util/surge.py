"""Olsa.Util.surge — the capacitor bank and its throttle.
Inventor's doctrine (Amendment 5): a capacitor has no throttle —
"it's all bam." So the throttle is built OUTSIDE the reservoir:
  (a) THE GATE — delivery is pulsed, never a flood; peak rate is
      capped, so peak heat stays low (the cooling solution).
  (b) THE STEPS — banks fire IN SEQUENCE, one at a time, so a big
      draw is a staircase, not an arc.
An unthrottled dump is an arc — arc-welder electricity. The gate
turns the arc into a feed.
"""
BANKS = 4
CAPACITY = 100.0        # units per bank
GATE_RATE = 10.0        # max units per pulse — the throttle setting
HEAT_PER_UNIT = 0.9     # heat added per unit delivered in one pulse
COOLING = 6.0           # heat shed between pulses

class Bank:
    def __init__(self, name):
        self.name = name
        self.charge = 0.0
    def __repr__(self):
        return f"{self.name}: {self.charge:.0f}/{CAPACITY:.0f}"

class Surge:
    def __init__(self):
        self.banks = [Bank(f"BANK-{i+1}") for i in range(BANKS)]
        self.heat = 0.0
        self.peak_heat = 0.0

    def trickle(self, units):
        """Micro-charge, spread thin — the atmospheric feed.
        Feeds the keeper scale, never the surge all at once."""
        per = units / BANKS
        for b in self.banks:
            b.charge = min(CAPACITY, b.charge + per)
        return self.total()

    def total(self):
        return sum(b.charge for b in self.banks)

    def _pulse(self, amount):
        self.heat += amount * HEAT_PER_UNIT
        self.peak_heat = max(self.peak_heat, self.heat)
        self.heat = max(0.0, self.heat - COOLING)

    def draw(self, amount):
        """THROTTLED draw: banks in sequence, gate-limited pulses.
        Returns a delivery report — steps, delivered, peak heat."""
        steps, delivered = [], 0.0
        for b in self.banks:
            while amount - delivered > 0 and b.charge > 0:
                pulse = min(GATE_RATE, b.charge, amount - delivered)
                b.charge -= pulse
                delivered += pulse
                self._pulse(pulse)
                steps.append(f"{b.name} pulse {pulse:.0f}u (heat {self.heat:.0f})")
            if delivered >= amount:
                break
        return {"delivered": delivered, "steps": steps,
                "peak_heat": self.peak_heat, "remaining": self.total()}

    def lightning(self):
        """OWNER-ONLY full dump: every bank, all at once. The bam.
        No gate, no steps — arc heat. Exists so the difference is
        on the record."""
        total = self.total()
        for b in self.banks:
            b.charge = 0.0
        self.heat += total * HEAT_PER_UNIT * 4   # arc multiplier
        self.peak_heat = max(self.peak_heat, self.heat)
        return {"delivered": total, "peak_heat": self.peak_heat}

    def status(self):
        return " | ".join(repr(b) for b in self.banks) + \
               f" || total {self.total():.0f}u, heat {self.heat:.0f}, peak {self.peak_heat:.0f}"
