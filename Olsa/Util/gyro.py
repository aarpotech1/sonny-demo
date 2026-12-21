"""Olsa.Util.gyro — the Auto-Balancing System (Option C).

The gyroscopic core stability of the Minty Moe robot,
compiled into code (DESIGN-SPEC: "Option C — Gyroscopic
Core Stability" and the Havok ragdoll reference).

The model:
  - The core carries a tilt state (pitch, roll, degrees).
  - POWERED: the gyro corrects every disturbance back
    toward level — the powered ragdoll holding its pose.
    The bipedal legs hook here: the same correction steers
    and guides the gait.
  - UNPOWERED: no correction. The body is a ragdoll —
    physics owns it, and a hard shock lays it flat.
  - RECOVER: power returns and the system rights itself
    from the ragdoll state back to stance. A fall is a
    state, not an ending.

Run: python3 Olsa/Util/gyro.py
"""

import random


class AutoBalancing:
    def __init__(self):
        self.pitch = 0.0
        self.roll = 0.0
        self.powered = True

    def disturb(self, pitch, roll):
        """A shock arrives: earthquake, shake, a drop."""
        self.pitch += pitch
        self.roll += roll
        if self.powered:
            self._correct()
        else:
            self._ragdoll()
        return self.state()

    def _correct(self):
        # The gyro works: each pass removes most of the tilt.
        while abs(self.pitch) > 0.5 or abs(self.roll) > 0.5:
            self.pitch *= 0.25
            self.roll *= 0.25
        self.pitch = round(self.pitch, 2)
        self.roll = round(self.roll, 2)

    def _ragdoll(self):
        # No power: a hard shock lays the body flat.
        if abs(self.pitch) > 45 or abs(self.roll) > 45:
            self.pitch = 90.0 if self.pitch >= 0 else -90.0
            self.roll = 0.0

    def cut_power(self):
        self.powered = False
        return self.state()

    def recover(self):
        """Power returns: right the body from any state."""
        self.powered = True
        self._correct()
        self.pitch = 0.0
        self.roll = 0.0
        return self.state()

    def state(self):
        if not self.powered and (abs(self.pitch) >= 90 or abs(self.roll) >= 90):
            stance = "RAGDOLL (unpowered — physics owns the body)"
        elif abs(self.pitch) <= 0.5 and abs(self.roll) <= 0.5:
            stance = "LEVEL (balanced, standing)"
        else:
            stance = "CORRECTING"
        return {"pitch": self.pitch, "roll": self.roll,
                "powered": self.powered, "stance": stance}


if __name__ == "__main__":
    random.seed(7)
    g = AutoBalancing()
    print("AUTO-BALANCING SYSTEM — Option C")
    print("Earthquake drill (powered):")
    for i in range(3):
        s = g.disturb(random.uniform(-60, 60), random.uniform(-60, 60))
        print(f"  shock {i + 1}: pitch {s['pitch']}, roll {s['roll']} — {s['stance']}")
    print("Power cut, then a hard shock:")
    g.cut_power()
    s = g.disturb(80, 10)
    print(f"  pitch {s['pitch']}, roll {s['roll']} — {s['stance']}")
    print("Power restored:")
    s = g.recover()
    print(f"  pitch {s['pitch']}, roll {s['roll']} — {s['stance']}")
    print("A fall is a state, not an ending.")
