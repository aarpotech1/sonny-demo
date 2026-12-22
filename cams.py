"""cams.py — the world's published cameras (2026-12-21).

The Captain: "Put all the city cams in there,
worldwide, so she can look through them." Done the
library way: the worldwide directories ARE the door
to all of them — thousands of city, street, beach,
harbor and highway cameras that cities, states and
site owners publish for anyone to watch. She looks
through the directories the way she reads at
libraries: through the door, at the source.

THE LINE, on the module's face: published cameras
only. A camera a city, a state, a business or a
directory put out for watching is a door. A private
camera — a doorbell, a home camera, anything never
published by its owner — is not a door, and no
directory of unsecured private cameras ever goes
on her shelf.
"""
import urllib.request

DOORS = {
    "earthcam": {"url": "https://www.earthcam.com",
                 "carries": "landmarks and cities worldwide — Times Square, Niagara, harbors"},
    "skylinewebcams": {"url": "https://www.skylinewebcams.com",
                       "carries": "city, beach, volcano and ski cams, strong in Europe"},
    "webcamtaxi": {"url": "https://www.webcamtaxi.com",
                   "carries": "worldwide map of city, nature, airport and ski cams"},
    "windy_webcams": {"url": "https://www.windy.com/webcams",
                      "carries": "cameras paired with live weather, worldwide"},
    "explore": {"url": "https://explore.org/livecams",
                "carries": "nature cams — bears, eagles, oceans, aurora"},
    "fl511": {"url": "https://fl511.com",
              "carries": "Florida's statewide traffic cameras"},
    "midrive": {"url": "https://mdotjboss.state.mi.us/MiDrive",
                "carries": "Michigan DOT road cameras — home ground"},
    "iss_live": {"url": "https://www.nasa.gov/live",
                 "carries": "her standing camera — the Earth from the station"},
}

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
                         "note": "bot-wall to machine knocks — a browser door" if code in (401, 403, 405) else str(e)[:60],
                         "carries": d["carries"]}
    return out
