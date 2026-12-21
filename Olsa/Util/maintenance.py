"""Olsa.Util.maintenance — the Gibson Office.

One compiled tool in the class of the great Windows cleaners,
built for this house, doing the three offices of the Purge
doctrine (DESIGN-SPEC: "The Purge and the Microfilm" and
"The Cleaning Office"):

  PURGE    expel waste — temp files, backups, stale caches.
  RECOVER  the SpinRite office (Gibson Research, the gold
           standard): verify every file against GENESIS;
           anything damaged is restored from the pristine
           reference copies, the way the seed rebuilds.
  DEFRAG   gather the lineage back into one contiguous
           order: the run logs are compacted into a single
           zipped microfilm and the manifest is reported
           in lineage order, seed to present.

Run: python3 Olsa/Util/maintenance.py
"""

import os
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import watchdog  # noqa: E402

BASE = watchdog.ROOT
JUNK_SUFFIXES = (".tmp", ".bak", "~", ".swp")
REFERENCE = os.path.join(BASE, "reference")
RESTORABLE = {  # working path -> pristine reference copy
    os.path.join("core", "GENESIS.md"): os.path.join(REFERENCE, "GENESIS.md"),
    os.path.join("core", "SPARK.md"): os.path.join(REFERENCE, "SPARK.md"),
    os.path.join("Olsa", "arp.py"): os.path.join(REFERENCE, "arp.py"),
}


def purge():
    removed = []
    for root, dirs, files in os.walk(BASE):
        if ".git" in root:
            continue
        for name in files:
            if name.endswith(JUNK_SUFFIXES):
                path = os.path.join(root, name)
                os.remove(path)
                removed.append(os.path.relpath(path, BASE))
        if "__pycache__" in dirs:
            cache = os.path.join(root, "__pycache__")
            for name in os.listdir(cache):
                os.remove(os.path.join(cache, name))
            os.rmdir(cache)
            removed.append(os.path.relpath(cache, BASE) + "/")
            dirs.remove("__pycache__")
    return removed


def recover():
    problems = watchdog.verify()
    restored, unrecoverable = [], []
    for problem in problems:
        kind, _, rel = problem.partition(": ")
        if kind == "CHANGED" and rel in RESTORABLE and os.path.exists(RESTORABLE[rel]):
            with open(RESTORABLE[rel], "rb") as src, open(os.path.join(BASE, rel), "wb") as dst:
                dst.write(src.read())
            restored.append(rel)
        else:
            unrecoverable.append(problem)
    return restored, unrecoverable


def defrag():
    log_dir = os.path.join(BASE, "logs")
    film = os.path.join(BASE, "door3", "microfilm.zip")
    packed = 0
    if os.path.isdir(log_dir):
        logs = [f for f in os.listdir(log_dir) if f.endswith(".log")]
        if logs:
            os.makedirs(os.path.dirname(film), exist_ok=True)
            with zipfile.ZipFile(film, "a", zipfile.ZIP_DEFLATED) as z:
                for name in logs:
                    z.write(os.path.join(log_dir, name), arcname=f"logs/{name}")
                    os.remove(os.path.join(log_dir, name))
                    packed += 1
    order = sorted(watchdog.hash_tree().keys())
    return packed, order


if __name__ == "__main__":
    print("THE GIBSON OFFICE — purge, recover, defrag")
    junk = purge()
    print(f"PURGE:   {len(junk)} waste item(s) expelled" + (f" — {', '.join(junk)}" if junk else ""))
    restored, bad = recover()
    print(f"RECOVER: {len(restored)} file(s) restored from reference" + (f" — {', '.join(restored)}" if restored else ""))
    for problem in bad:
        print(f"         UNRECOVERED: {problem}")
    packed, order = defrag()
    print(f"DEFRAG:  {packed} log(s) compacted to the microfilm; lineage in order, {len(order)} files, seed to present")
    print("House is in order." if not bad else "House needs the owner's eye — see above.")
