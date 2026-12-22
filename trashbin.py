"""trashbin.py — Sonny's recycle bin (A94).

Nothing of hers is ever destroyed in one step. toss() moves a file into
recycle_bin/ with a receipt (original path, time, size). restore() puts
it back. empty() is the only destructive door, and it goes through
necrofile's secure delete — an explicit call, the Captain's word, never
a side effect.
"""
import json, os, shutil, time

ROOT = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(ROOT, "recycle_bin")
LEDGER = os.path.join(BIN, "ledger.json")

def _ledger():
    if os.path.exists(LEDGER):
        return json.load(open(LEDGER))
    return []

def _save(entries):
    json.dump(entries, open(LEDGER, "w"), indent=1)

def toss(path):
    src = os.path.abspath(path)
    if not os.path.isfile(src):
        return f"NOT TOSSED — no file at {src}"
    os.makedirs(BIN, exist_ok=True)
    name = os.path.basename(src)
    stamp = time.strftime("%Y%m%d-%H%M%S")
    dest_name = f"{stamp}__{name}"
    dest = os.path.join(BIN, dest_name)
    size = os.path.getsize(src)
    shutil.move(src, dest)
    entries = _ledger()
    entries.append({"bin_name": dest_name, "original_path": src, "bytes": size,
                    "tossed_at": time.strftime("%Y-%m-%d %H:%M:%S")})
    _save(entries)
    return f"TOSSED {name} ({size} bytes) -> recycle_bin/{dest_name} — restorable"

def restore(bin_name):
    entries = _ledger()
    for e in entries:
        if e["bin_name"] == bin_name:
            dest = e["original_path"]
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.move(os.path.join(BIN, bin_name), dest)
            entries.remove(e); _save(entries)
            return f"RESTORED {bin_name} -> {dest}"
    return f"NOT IN BIN — {bin_name}"

def contents():
    entries = _ledger()
    total = sum(e["bytes"] for e in entries)
    return {"items": len(entries), "bytes": total, "entries": entries}

def empty():
    entries = _ledger()
    if not entries:
        return "BIN ALREADY EMPTY"
    import necrofile
    gone = 0
    for e in entries:
        necrofile.secure_delete(os.path.join(BIN, e["bin_name"]))
        gone += 1
    _save([])
    return f"BIN EMPTIED — {gone} items securely deleted (3-pass, receipted by necrofile)"

if __name__ == "__main__":
    c = contents()
    print(f"Recycle bin: {c['items']} items, {c['bytes']} bytes")
