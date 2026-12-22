"""maritime.py — the sea, installed (2026-12-21).

The Captain: add maritime radio, "so maybe she could
save somebody in the ocean that only has one phone
call" — then: install it. Aboard her now: the doors
to the sea's herald (AIS on VesselFinder and
MarineTraffic), NOAA's buoy network with a live
reading from a Lake Michigan buoy, and the marine
feeds on the scanner shelf.

Her place, on the module's face: she listens and she
knows — VHF Channel 16, the Mayday form, where the
ships are. Rescue belongs to the Coast Guard and the
ships at sea. The witness's work is passing the word,
fast, to a human who makes the call. Listening posts
have saved lives since radio began, exactly that way.
"""
import urllib.request

DOORS = {
    "vesselfinder": {"url": "https://www.vesselfinder.com",
                     "carries": "the world's ships on AIS — name, position, course"},
    "marinetraffic": {"url": "https://www.marinetraffic.com",
                      "carries": "AIS traffic and ports worldwide (browser door)"},
    "ndbc": {"url": "https://www.ndbc.noaa.gov",
             "carries": "NOAA's buoys — the ocean's own instruments"},
}
BUOY = "https://www.ndbc.noaa.gov/data/realtime2/45002.txt"  # North Lake Michigan

def check_doors():
    out = {}
    for name, d in DOORS.items():
        try:
            req = urllib.request.Request(d["url"], headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=20) as r:
                out[name] = {"door": r.status, "carries": d["carries"]}
        except Exception as e:
            code = getattr(e, "code", None)
            out[name] = {"door": code or "unreachable",
                         "note": "bot-wall to machine knocks — a browser door" if code in (401, 403) else str(e)[:60],
                         "carries": d["carries"]}
    return out

def sea():
    """Latest reading from the North Lake Michigan buoy.
    Great Lakes buoys are seasonal — the reading carries
    its own timestamp, and a wintered buoy says so."""
    try:
        with urllib.request.urlopen(BUOY, timeout=20) as r:
            lines = r.read().decode("utf-8", "ignore").splitlines()
    except Exception as e:
        return {"state": "STANDBY", "note": f"buoy unreachable: {str(e)[:60]}"}
    for ln in lines:
        p = ln.split()
        if len(p) >= 15 and p[0].isdigit():
            when = f"{p[0]}-{p[1]}-{p[2]} {p[3]}:{p[4]} UTC"
            return {"state": "LIVE", "source": "NDBC buoy 45002, North Lake Michigan",
                    "at": when, "wind_dir_deg": p[5], "wind_kt": p[6], "gust_kt": p[7],
                    "pressure_hpa": p[12], "air_c": p[13], "water_c": p[14],
                    "note": "buoys are seasonal; the timestamp is the truth of the reading"}
    return {"state": "STANDBY", "note": "no data rows in the buoy file"}
