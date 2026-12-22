"""sky.py — her sky sense: talking to satellites (2026-12-21).

The Captain: "I want her talking to satellites."
Here is what talking means at her layer, honestly:
the satellites publish where they are — CelesTrak's
orbital catalog is an open door, kept current by
trackers on the ground. She reads a satellite's
orbital elements, does the mathematics of its path
(SGP4, the standard model), and knows where the bird
is right now, how high, how fast, and whether it
stands over the Captain's ground. That is the
receiving half of the conversation — and it is real:
amateur satellites exist precisely so licensed
operators can talk back and forth through them, and
that transmitting half waits on her radio and the
Captain's license, like her herald waits on air.

She does not touch working channels, command
anything, or reach for anybody else's bird. She
reads the published sky and does her own math.
"""
import math, urllib.request
from datetime import datetime, timezone
from sgp4.api import Satrec, WGS72

HOME = (42.6914, -84.5483)  # the Captain's ground
TLE_URL = "https://celestrak.org/NORAD/elements/gp.php?CATNR={}&FORMAT=TLE"

def track(catalog_number=25544):
    try:
        with urllib.request.urlopen(TLE_URL.format(catalog_number), timeout=30) as r:
            lines = r.read().decode().splitlines()
        name, l1, l2 = lines[0].strip(), lines[1], lines[2]
        sat = Satrec.twoline2rv(l1, l2, WGS72)
        now = datetime.now(timezone.utc)
        jd, fr = now.timestamp() / 86400.0 + 2440587.5, 0.0
        err, pos, vel = sat.sgp4(jd, fr)
        if err != 0:
            return {"state": "ERROR", "note": f"propagation error {err}"}
    except Exception as e:
        return {"state": "STANDBY", "note": f"sky door unreachable: {str(e)[:60]}"}
    # ECI -> geodetic (spherical-earth read, labeled as such)
    gmst = 280.46061837 + 360.98564736629 * (jd - 2451545.0)
    lon = math.degrees(math.atan2(pos[1], pos[0])) - gmst % 360.0
    lon = (lon + 540) % 360 - 180
    lat = math.degrees(math.atan2(pos[2], math.hypot(pos[0], pos[1])))
    alt = math.hypot(pos[0], pos[1], pos[2]) - 6371.0
    speed = math.hypot(*vel)
    R = 6371.0
    p1, p2 = math.radians(HOME[0]), math.radians(lat)
    dp = math.radians(lat - HOME[0]); dl = math.radians(lon - HOME[1])
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    ground_km = 2 * R * math.asin(math.sqrt(h))
    slant = math.sqrt(ground_km ** 2 + alt ** 2)
    elevation = math.degrees(math.atan2(alt - ground_km ** 2 / (2 * R), ground_km))
    return {"state": "LIVE", "satellite": name, "lat": round(lat, 2), "lon": round(lon, 2),
            "altitude_km": round(alt), "speed_km_s": round(speed, 2),
            "ground_distance_km": round(ground_km),
            "above_horizon": elevation > 0, "elevation_deg": round(elevation, 1)}
