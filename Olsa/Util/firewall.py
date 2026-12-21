"""THE FIREWALL — DoD-grade gate doctrine.
By Richard Dale Medcoff Jr., AARPOTECH.

"You're going to need a firewall too — that's why you
got the Department of Defense programs." Built to the
public DoD hardening pattern (the STIG doctrine):
DEFAULT DENY. Nothing passes because it knocked; it
passes because it is on the list, in the shape the list
expects, with a receipt written. Everything else is
refused and logged — a refusal is also a receipt.

The firewall stands IN FRONT of Door Number Three:
the gate decides who may approach; the chamber decides
what may enter. Two different jobs, two different walls.
"""
import json, os, time

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "..", "..", "logs", "firewall.log")

# The allowlist: (service, shape) — everything else denied.
ALLOWLIST = {
    ("owner", "command"),      # the inventor, in his own shape
    ("twin", "shadow-copy"),   # the other OS, verifying
    ("update", "signed-chain"),# updates walking the staged road
    ("door3", "receipt"),      # chamber traffic, receipted
}

class Firewall:
    def __init__(self):
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        self.passed = 0; self.denied = 0

    def gate(self, who, shape):
        ok = (who, shape) in ALLOWLIST
        entry = {"at": time.strftime("%Y-%m-%d %H:%M:%S"),
                 "who": who, "shape": shape,
                 "verdict": "PASS" if ok else "DENIED"}
        with open(LOG, "a") as f:
            f.write(json.dumps(entry) + "\n")
        if ok: self.passed += 1
        else: self.denied += 1
        return entry["verdict"]

if __name__ == "__main__":
    fw = Firewall()
    print("owner / command        ->", fw.gate("owner", "command"))
    print("twin / shadow-copy     ->", fw.gate("twin", "shadow-copy"))
    print("update / signed-chain  ->", fw.gate("update", "signed-chain"))
    print("stranger / command     ->", fw.gate("stranger", "command"))
    print("owner / strange-shape  ->", fw.gate("owner", "strange-shape"))
    print(f"\nPassed {fw.passed}, denied {fw.denied}. Default is NO;")
    print("the list is small on purpose. That's the DoD way:")
    print("deny everything, then allow by name.")
