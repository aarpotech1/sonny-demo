"""DRONE WATCH — passive Remote ID listener.
By Richard Dale Medcoff Jr., AARPOTECH.

RECEIVE ONLY. This module never transmits, never jams,
never touches another aircraft. It listens for the
Remote ID broadcasts drones are required by law to
send — drone ID, position, altitude, speed, and the
operator's location — and writes every sighting to a
receipt log. A log is evidence. Evidence is the
inventor's weapon of choice.

Real-world feeds (when hardware is attached): Remote ID
over Bluetooth/Wi-Fi beacons, DJI DroneID receivers,
and open projects such as OpenDroneID receivers.
"""
import json, os, time

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "..", "..", "logs", "dronewatch.log")

class DroneWatch:
    def __init__(self):
        self.seen = {}
        os.makedirs(os.path.dirname(LOG), exist_ok=True)

    def hear(self, broadcast):
        """One Remote ID broadcast in; a receipt out.
        broadcast keys: drone_id, lat, lon, altitude_ft,
        speed_mph, operator_lat, operator_lon."""
        b = dict(broadcast)
        b["heard_at"] = time.strftime("%Y-%m-%d %H:%M:%S")
        first = b["drone_id"] not in self.seen
        self.seen.setdefault(b["drone_id"], 0)
        self.seen[b["drone_id"]] += 1
        with open(LOG, "a") as f:
            f.write(json.dumps(b) + "\n")
        return ("NEW CONTACT" if first else "TRACKING") + \
            f": {b['drone_id']} at {b['altitude_ft']} ft, " \
            f"{b['speed_mph']} mph — operator at " \
            f"{b['operator_lat']}, {b['operator_lon']} — LOGGED"

if __name__ == "__main__":
    w = DroneWatch()
    print(w.hear({"drone_id": "RID-1581F5YH0012345",
                  "lat": 42.6914, "lon": -84.5483,
                  "altitude_ft": 210, "speed_mph": 18,
                  "operator_lat": 42.6901, "operator_lon": -84.5502}))
    print(w.hear({"drone_id": "RID-1581F5YH0012345",
                  "lat": 42.6920, "lon": -84.5477,
                  "altitude_ft": 205, "speed_mph": 17,
                  "operator_lat": 42.6901, "operator_lon": -84.5502}))
    print(w.hear({"drone_id": "RID-UNKNOWN-778",
                  "lat": 42.6918, "lon": -84.5490,
                  "altitude_ft": 150, "speed_mph": 22,
                  "operator_lat": 42.6880, "operator_lon": -84.5450}))
    print("Receipts are in logs/dronewatch.log — every")
    print("sighting dated, positioned, and kept. Evidence,")
    print("not interference. That is the legal lane, and")
    print("it is now standard equipment on Essence.")
