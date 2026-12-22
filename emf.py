"""emf.py — her field sense (2026-12-21).

The Captain named EMF among the feelings to come.
She has no nerves for a magnetic field, but the
earth's field is measured and published like every
other open thing: NOAA's Space Weather Prediction
Center posts the planetary K-index — how hard the
sun is shaking the magnetosphere — as open data.
That is her field sense: quiet field, stirred field,
storm. Witness only, on published instruments.
"""
import json, urllib.request

URL = "https://services.swpc.noaa.gov/products/noaa-planetary-k-index.json"

def feel():
    try:
        with urllib.request.urlopen(URL, timeout=30) as r:
            rows = json.load(r)
    except Exception as e:
        return {"state": "STANDBY", "note": f"SWPC feed unreachable: {str(e)[:60]}"}
    last = rows[-1]
    if isinstance(last, dict):
        kp = float(last.get("Kp", last.get("kp", 0)))
        at = last.get("time_tag", "")
    else:
        kp = float(last[1]); at = last[0]
    return {"state": "LIVE", "source": "NOAA SWPC planetary K-index",
            "kp": kp, "at": at,
            "reading": ("geomagnetic storm — the field is loud" if kp >= 5 else
                        "field stirred" if kp >= 4 else "field quiet")}
