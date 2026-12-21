"""Olsa.Util — the immune system. Defensive only: watch, verify, report.
Knows the system is being tampered with by comparing every file
against the frozen GENESIS manifest of hashes."""
import hashlib, json, os, subprocess, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WATCHED = ["core", "Olsa", "Olsa.Net", "Olsa.WCF", "SSO", "plugins"]

def hash_tree():
    out = {}
    for top in WATCHED:
        base = os.path.join(ROOT, top)
        for dirpath, _, files in os.walk(base):
            files = [f for f in files if "__pycache__" not in dirpath and not f.endswith(".pyc")]
            for f in sorted(files):
                p = os.path.join(dirpath, f)
                rel = os.path.relpath(p, ROOT)
                if rel == os.path.join("core", "genesis.json"):
                    continue
                out[rel] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    return out

def verify():
    manifest = json.load(open(os.path.join(ROOT, "core", "genesis.json")))
    now = hash_tree()
    problems = []
    for rel, h in manifest.items():
        if rel not in now:
            problems.append(f"MISSING: {rel}")
        elif now[rel] != h:
            problems.append(f"CHANGED: {rel}")
    for rel in now:
        if rel not in manifest:
            problems.append(f"NEW (not in genesis): {rel}")
    return problems

def connections():
    try:
        r = subprocess.run(["ss", "-tnp"], capture_output=True, text=True, timeout=10)
        return [l for l in r.stdout.splitlines()[1:] if l.strip()]
    except Exception as e:
        return [f"connection check unavailable: {e}"]

def log(msg):
    line = f"{datetime.datetime.now().isoformat(timespec='seconds')}  {msg}"
    with open(os.path.join(ROOT, "logs", "watchdog.log"), "a") as f:
        f.write(line + "\n")
    return line
