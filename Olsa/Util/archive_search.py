"""THE ARCHIVE SEARCH — her search bar into SourceForge.
By Richard Dale Medcoff Jr., AARPOTECH.

The inventor's order: "You can search SourceForge.net
for old code — put that in our search bar for our
robot." SourceForge (est. 1999) is the attic of the
open-source world: the old code lives there. This
module is her librarian for it — give it a term, it
asks the attic, and brings back the projects it finds.
Retrieval is READ-ONLY: she looks, she logs, and
anything ever brought home goes through Door Number
Three like everything else.
"""
import re, urllib.parse, urllib.request

BASE = "https://sourceforge.net/directory/?q="

def search(term, limit=8):
    url = BASE + urllib.parse.quote(term)
    req = urllib.request.Request(url, headers={
        "User-Agent": "Mozilla/5.0 (EssenceRX2 ArchiveSearch)"})
    try:
        html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
    except Exception as e:
        return {"term": term, "url": url, "found": [], "error": str(e)}
    names = []
    for m in re.finditer(r'href="/projects/([a-zA-Z0-9._-]+)/?"', html):
        n = m.group(1)
        if n not in names and n not in ("create", "login"):
            names.append(n)
        if len(names) >= limit:
            break
    return {"term": term, "url": url, "found": names, "error": None}

if __name__ == "__main__":
    import sys
    term = " ".join(sys.argv[1:]) or "dos disk utilities"
    r = search(term)
    print(f"ARCHIVE SEARCH: '{r['term']}'")
    print(f"  attic door: {r['url']}")
    if r["error"]:
        print(f"  the attic didn't answer ({r['error']}) — the")
        print("  search bar stands; the door can be opened by hand.")
    elif r["found"]:
        print("  projects on the shelf:")
        for n in r["found"]:
            print(f"   - {n}  (sourceforge.net/projects/{n})")
    else:
        print("  no shelf labels matched — try broader words.")
