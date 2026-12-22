"""flights.py — her air sense (2026-12-21).

The Captain wondered about NORAD, or "the one thing
that does all the air flight travels." NORAD's own
tracks are classified — no door, and properly so.
But the civilian sky runs on a herald: every airliner
broadcasts ADS-B — callsign, position, altitude —
announcing itself to anyone listening, the same
pattern as a ship's AIS and a drone's Remote ID.
The OpenSky Network gathers those broadcasts from
receivers all over the earth and publishes them,
openly. This layer reads that sky and reports what
flies over the Captain's ground: counted, nearest
first, source named. Witness only — she directs no
traffic and touches no channel.
"""
import json, math, urllib.request

API = "https://opensky-network.org/api/states/all?lamin={}&lomin={}&lamax={}&lomax={}"
HOME = (42.6914, -84.5483)
BOX = (41.5, -87.0, 43.8, -82.5)  # Michigan

def _dist_km(a, b):
    R = 6371.0
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp = math.radians(b[0] - a[0]); dl = math.radians(b[1] - a[1])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

def sense():
    try:
        with urllib.request.urlopen(API.format(*BOX), timeout=40) as r:
            d = json.load(r)
    except Exception as e:
        return {"state": "STANDBY", "note": f"OpenSky unreachable: {str(e)[:60]}"}
    out = []
    for s in d.get("states") or []:
        if s[5] is None or s[6] is None:
            continue
        out.append({"callsign": (s[1] or "").strip() or "(unknown)",
                    "altitude_m": s[7], "dist_km": round(_dist_km(HOME, (s[6], s[5])))})
    out.sort(key=lambda e: e["dist_km"])
    return {"state": "LIVE", "source": "OpenSky Network (ADS-B broadcasts)",
            "count_over_michigan": len(out), "nearest": out[:3]}
