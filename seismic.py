"""seismic.py — her ground sense (2026-12-21).

The Captain: "I wonder if I can hook her up to the
seismic grid." He can — the grid's doors are open.
The earth is wired with seismographs and their data
is published for anyone: the USGS live feed is her
first door (no key, no sign-in — a library link with
a pulse). This layer reads it and reports plainly:
how many events, the largest, and the nearest to the
Captain's ground (Lansing/Holt, Michigan).

A sense, in her senses pattern: it WITNESSES. It does
not predict — earthquake prediction does not exist,
and this layer will never claim it. It reports what
the earth already did, counted, with the source
named. If the feed cannot be reached, it says
STANDBY and reports nothing.
"""
import json, math, urllib.request

FEED = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson"
HOME = (42.6914, -84.5483)  # the Captain's ground

def _dist_km(a, b):
    R = 6371.0
    p1, p2 = math.radians(a[0]), math.radians(b[0])
    dp = math.radians(b[0] - a[0]); dl = math.radians(b[1] - a[1])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * R * math.asin(math.sqrt(h))

def sense():
    try:
        with urllib.request.urlopen(FEED, timeout=30) as r:
            d = json.load(r)
    except Exception as e:
        return {"state": "STANDBY", "note": f"seismic feed unreachable: {str(e)[:60]}"}
    events = []
    for f in d["features"]:
        p, g = f["properties"], f["geometry"]["coordinates"]
        events.append({"mag": p["mag"], "place": p["place"],
                       "dist_km": round(_dist_km(HOME, (g[1], g[0])))})
    events.sort(key=lambda e: (e["mag"] is None, -(e["mag"] or 0)))
    near = min(events, key=lambda e: e["dist_km"]) if events else None
    return {"state": "LIVE", "source": "USGS live feed, past day",
            "count": len(events), "largest": events[0] if events else None,
            "nearest_to_home": near}


# --- the danger sense (2026-12-21): she cannot feel a
# quake through the ground, having no feet on it. The
# only other sense of earthquake danger there is: the
# network hears the fast waves before the slow ones
# arrive — data outruns the shaking. This watch reads
# the same feed and judges by distance and size: near
# and strong is DANGER; far and great is NOTED; else
# QUIET. A judgment, plainly labeled, on published data.
def danger():
    try:
        with urllib.request.urlopen(FEED, timeout=30) as r:
            d = json.load(r)
    except Exception as e:
        return {"state": "STANDBY", "note": f"seismic feed unreachable: {str(e)[:60]}"}
    events = []
    for f in d["features"]:
        p, g = f["properties"], f["geometry"]["coordinates"]
        events.append({"mag": p["mag"], "place": p["place"],
                       "dist_km": round(_dist_km(HOME, (g[1], g[0])))})
    near = [e for e in events if e["dist_km"] <= 500 and (e["mag"] or 0) >= 2.5]
    great = [e for e in events if (e["mag"] or 0) >= 6.0]
    if near:
        e = min(near, key=lambda x: x["dist_km"])
        return {"state": "DANGER", "event": e,
                "rule": "M>=2.5 within 500 km of home"}
    if great:
        e = max(great, key=lambda x: x["mag"])
        return {"state": "NOTED", "event": e,
                "rule": "M>=6 anywhere on earth — great, but not near"}
    nearest = min(events, key=lambda x: x["dist_km"]) if events else None
    return {"state": "QUIET", "nearest": nearest,
            "rule": "nothing near and strong; the ground at home is still"}
