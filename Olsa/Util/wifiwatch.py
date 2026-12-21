"""WI-FI WATCH — passive network listener.
By Richard Dale Medcoff Jr., AARPOTECH.

Third sense in the suite: Drone Watch hears the sky,
the Threat Library knows the tricks, Wi-Fi Watch reads
the air for networks. Networks announce themselves —
name, strength, and whether they wear a lock — in
broadcast beacons meant to be heard. Listening to what
is broadcast is detection. Joining a network that is
not yours, or reading its traffic, is NOT this module
and is forbidden by the house (detection only, the
inventor's standing order, Dec 21, 2026).

On real hardware the scan comes from the device's own
radio (the same list a phone's Wi-Fi screen shows).
Every sighting is logged with a receipt.
"""
import json, os, time

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "..", "..", "logs", "wifiwatch.log")

class WifiWatch:
    def __init__(self):
        os.makedirs(os.path.dirname(LOG), exist_ok=True)

    def hear(self, network):
        """One beacon in: classified, receipted, logged.
        network keys: ssid, signal_pct, security
        ('OPEN', 'WPA2', 'WPA3', 'WEP')."""
        n = dict(network)
        n["heard_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        with open(LOG, "a") as f:
            f.write(json.dumps(n) + "\n")
        if n["security"] == "OPEN":
            return (f"OPEN NETWORK: '{n['ssid']}' at {n['signal_pct']}% "
                    f"— no lock. Anyone can join; nothing on it is private. LOGGED")
        return (f"Secured ({n['security']}): '{n['ssid']}' at {n['signal_pct']}% — LOGGED")

if __name__ == "__main__":
    w = WifiWatch()
    for net in [
        {"ssid": "HomeNet-5G", "signal_pct": 92, "security": "WPA3"},
        {"ssid": "xfinitywifi", "signal_pct": 64, "security": "OPEN"},
        {"ssid": "CoffeeShop Guest", "signal_pct": 47, "security": "OPEN"},
        {"ssid": "NETGEAR-2.4", "signal_pct": 38, "security": "WPA2"},
        {"ssid": "OldRouter", "signal_pct": 21, "security": "WEP"},
    ]:
        print(w.hear(net))
    print("\nThe air is full of announcements. She hears")
    print("them all, joins none that aren't hers, and")
    print("keeps the receipts. Detection only.")

# --- The Sniffer: every emitter has a signature ---------
# "Anything emitting Wi-Fi has a signature." (Inventor.)
# A device announces more than a network name: its radio
# fingerprint — maker prefix, beacon rhythm, what it asks
# for. The sniffer reads fingerprints of emitters around
# her and checks them against the known registry. An
# emitter with no match is UNKNOWN — not an enemy, a
# question. Knowing what you're fighting before you get
# it is the whole point. Passive only: she listens to
# broadcasts; she never answers, joins, or probes back.

VENDOR_SIGNS = {
    "F4:03:43": "drone controller family (DJI-style prefix)",
    "60:38:E0": "phone family (Apple-style prefix)",
    "3C:7A:9F": "router family (infrastructure)",
    "B8:27:EB": "single-board computer family (Pi-style)",
}

KNOWN_EMITTERS = {"F4:03:43:11:22:33", "3C:7A:9F:44:55:66"}

def fingerprint(mac, kind):
    prefix = mac[:8].upper()
    maker = VENDOR_SIGNS.get(prefix, "unrecognized maker")
    known = mac.upper() in KNOWN_EMITTERS
    return {
        "mac": mac, "kind": kind, "maker": maker,
        "standing": "KNOWN — in the registry" if known
                    else "UNKNOWN EMITTER — a question, logged",
    }
