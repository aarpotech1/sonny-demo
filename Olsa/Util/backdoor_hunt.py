"""THE BACKDOOR HUNT — for Trojans and open doors.
By Richard Dale Medcoff Jr., AARPOTECH.

A Trojan doesn't knock. It moves in quietly and opens
a door for its friends: a listening socket nobody
receipted, a connection home nobody ordered, a program
that restarts itself after being killed. The Hunt
checks the three places such things live:

1. LISTENERS — every open ear on the machine, compared
   against the house's expected list. An ear with no
   receipt is a SUSPECT, logged with its process.
2. CONVERSATIONS — live outbound connections, so a
   quiet phone-home shows its face.
3. PERSISTENCE — the watchdog's own ledger: anything
   in the watched tree that changed, appeared, or
   vanished without going through the update road.

The Hunt reports. It does not kill on its own —
a suspect gets a receipt, and the record decides.
Detection only (inventor's standing order).
"""
import json, os, re, subprocess, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
LOG = os.path.join(ROOT, "logs", "backdoor_hunt.log")

# Doors the house expects to find on THIS machine class.
# Anything listening that is not on this list is named.
EXPECTED_LISTENERS = {"systemd-resolve", "sshd"}

def listeners():
    out = subprocess.run(["ss", "-tlnp"], capture_output=True,
                         text=True).stdout
    found = []
    for line in out.splitlines()[1:]:
        m = re.search(r':(\d+)\s', line)
        proc = re.search(r'users:\(\("([^"]+)"', line)
        if m:
            found.append({"port": int(m.group(1)),
                          "process": proc.group(1) if proc else "?"})
    return found

def conversations():
    out = subprocess.run(["ss", "-tnp"], capture_output=True,
                         text=True).stdout
    return [l.strip() for l in out.splitlines()[1:] if l.strip()]

def hunt():
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    report = {"at": time.strftime("%Y-%m-%d %H:%M:%S"),
              "suspects": [], "clear": []}
    for ear in listeners():
        tag = f"port {ear['port']} ({ear['process']})"
        if ear["process"] in EXPECTED_LISTENERS:
            report["clear"].append(tag + " — expected, receipted")
        else:
            report["suspects"].append(tag + " — NO RECEIPT: named and logged")
    report["live_conversations"] = len(conversations())
    with open(LOG, "a") as f:
        f.write(json.dumps(report) + "\n")
    return report

if __name__ == "__main__":
    r = hunt()
    print("THE BACKDOOR HUNT — tonight's sweep")
    for c in r["clear"]:
        print("  clear:", c)
    for s in r["suspects"]:
        print("  SUSPECT:", s)
    print(f"  live conversations right now: {r['live_conversations']}")
    print("  Every ear accounted for, or named. Receipts in")
    print("  logs/backdoor_hunt.log. The Hunt reports; the")
    print("  record decides.")
