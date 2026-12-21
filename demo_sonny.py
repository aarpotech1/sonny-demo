# SONNY 1.0 — PUBLIC DEMO. Run: python3 demo_sonny.py
# Exercises the house live: seal, power, chamber, balance, and the Gronk seat.
import sys; sys.path.insert(0, ".")
print("=== SONNY 1.0 DEMO ===")
from Olsa.Util import watchdog
p = watchdog.verify()
print("Genesis seal:", "CLEAN" if not p else p)
from Olsa.Util.surge import Surge
s = Surge(); s.trickle(200); s.draw(120)
print("Power:", s.status())
from Olsa.Util import chamber
print("Door #3 chamber:", chamber.intake("demo-probe", b"hello sonny").get("outcome"))
from Olsa.Util.gyro import AutoBalancing
g = AutoBalancing(); g.disturb(24, -18)
print("Balance after a 24/-18 knock:", g.state()["stance"])
import gronk_seat
a = gronk_seat.ask("did anybody tamper with my files, and are you standing level?")
print("Gronk seat woke:", a["experts_awake"], "(2 of 8 — the haircut)")
print("=== Sonny is the final build of the AARPOTECH line. She is not for sale. ===")
