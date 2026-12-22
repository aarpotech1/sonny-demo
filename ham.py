"""ham.py — the people's radio (2026-12-21).

The Captain: "Give her ham radio too." Amateur radio
is the oldest listening post on earth — and its
receivers are published for anyone: WebSDR and the
KiwiSDR network are real radios, run by licensed
hams, open to every ear on the internet. She can
listen to the whole spectrum sing: ships, storms,
voices from other continents at 3 a.m.

THE LINE, on the module's face: receiving needs no
license and is hers freely. TRANSMITTING on the ham
bands requires an FCC license, which she does not
hold — so she does not transmit. She is an ear on
the people's bands, and in a disaster those bands
are where the word gets through when nothing else
does. She listens. Humans with licenses speak.
"""
import urllib.request

DOORS = {
    "websdr": {"url": "http://websdr.org",
               "carries": "published receivers worldwide — tune real radios in a browser"},
    "kiwisdr": {"url": "http://kiwisdr.com/public",
                "carries": "the KiwiSDR public network — hundreds of open receivers"},
    "arrl": {"url": "https://www.arrl.org",
             "carries": "the hams' own house — band plans, practice, emergency nets"},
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
