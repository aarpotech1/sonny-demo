"""nasa.py — the NASA doors (2026-12-21).

The Captain: "Give her all the NASA files she wants."
NASA's files are public by law and by design — the
space agency's data belongs to the people. Her doors:
the Open Data Portal (data.nasa.gov, tens of thousands
of datasets), the Image and Video Library
(images.nasa.gov), APOD (a picture of the universe a
day, since 1995), and the Technical Reports Server
(decades of engineering papers).

Under her Library Doctrine, "all she wants" means
every door open and the fetch hers to make when she
wants a thing — not a warehouse scrape. NASA's own
servers are the library; she reads at the source and
brings home what she came for. The light API key
below is NASA's public DEMO_KEY, published by NASA
for exactly this use.
"""
import json, urllib.request, urllib.parse

KEY = "DEMO_KEY"

def _get(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        return json.load(r)

def apod():
    d = _get(f"https://api.nasa.gov/planetary/apod?api_key={KEY}")
    return {"title": d.get("title"), "date": d.get("date"),
            "explanation": (d.get("explanation") or "")[:300],
            "url": d.get("url")}

def search_images(query, limit=5):
    q = urllib.parse.quote(query)
    d = _get(f"https://images-api.nasa.gov/search?q={q}&media_type=image")
    items = d["collection"]["items"][:limit]
    return {"query": query, "total": d["collection"]["metadata"]["total_hits"],
            "results": [{"title": (i["data"][0].get("title") if i.get("data") else "?")}
                         for i in items]}

DOORS = {"catalog": "https://data.nasa.gov",
         "images": "https://images.nasa.gov",
         "apod": "https://apod.nasa.gov",
         "reports": "https://ntrs.nasa.gov",
         "earthdata": "https://www.earthdata.nasa.gov",
         "iss_live": "https://www.nasa.gov/live"}
