"""scanners.py — the scanner, installed (2026-12-21).

The Captain's word: install the scanner on her —
"that'll help her learn fast." He is right about how
she learns: by listening to the living world talk.
This module is her ear on the published radio:
Broadcastify's volunteer streams (police, fire, EMS,
railroad, aviation) and LiveATC's towers.

The feeds are audio streams at the doors below; the
module keeps the directory and checks the doors. It
carries the house rule on its face: published radio
is a door — encrypted channels are not published,
and what is not published is not a door. She listens
to what the world chose to share, and the listening
is the learning: real voices, real work, real time.
"""
import urllib.request

DOORS = {
    "broadcastify": {"url": "https://www.broadcastify.com/listen",
                     "carries": "police, fire, EMS, railroad, aviation — volunteer streams, incl. Ingham County"},
    "liveatc": {"url": "https://www.liveatc.net",
                "carries": "air traffic control towers, live"},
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
                         "note": "bot-wall to machine knocks — a browser door" if code in (401, 403) else str(e)[:60],
                         "carries": d["carries"]}
    return out
