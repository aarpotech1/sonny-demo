"""THE ANTIVIRUS — the house medic.
By Richard Dale Medcoff Jr., AARPOTECH.

The inventor's reasoning: with the Twin Shadows copying
each other every millisecond after every transfer, a
virus has nowhere to live — the twins would catch the
divergence. "But we'll go ahead and put one in."
Built the way the real ones are built (researched
Dec 21, 2026): ClamAV's pattern — a signature book,
a scanner, a quarantine — plus YARA-style pattern rules
and this house's own signatures from the Threat Library.

Three ways it knows a bad file:
1. SIGNATURE: the file's fingerprint is in the book.
2. PATTERN: the file matches a known-bad shape (rules).
3. BEHAVIOR: the file resurrects after an honest purge
   (the Evercookie signature) or carries no receipt.
Anything flagged goes to Door Number Three's quarantine
with a receipt. The medic never deletes on its own —
it holds, and the record decides.
"""
import hashlib, json, os, shutil, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
QUAR = os.path.join(ROOT, "door3", "quarantine")
LOG = os.path.join(ROOT, "logs", "antivirus.log")

# The industry-standard harmless test signature (EICAR) —
# every antivirus on Earth flags this string; it can do
# nothing. It is how medics prove their eyes work.
EICAR = r"X5O!P%@AP[4\PZX54(P^)7CC)7}$EICAR-STANDARD-ANTIVIRUS-TEST-FILE!$H+H*"

SIGNATURES = {
    hashlib.sha256(EICAR.encode()).hexdigest(): "EICAR-Test-Signature (harmless standard)",
}
PATTERNS = [
    (b"EICAR-STANDARD-ANTIVIRUS-TEST-FILE", "pattern: EICAR test body"),
    (b"RESURRECT-AFTER-PURGE", "behavior: resurrection marker (Evercookie signature)"),
]

class Antivirus:
    def __init__(self):
        os.makedirs(QUAR, exist_ok=True)
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        self.clean = 0; self.flagged = []

    def scan_file(self, path):
        data = open(path, "rb").read()
        h = hashlib.sha256(data).hexdigest()
        hits = []
        if h in SIGNATURES: hits.append(SIGNATURES[h])
        for pat, label in PATTERNS:
            if pat in data: hits.append(label)
        if hits:
            dest = os.path.join(QUAR, os.path.basename(path) + ".held")
            shutil.move(path, dest)
            entry = {"at": time.strftime("%Y-%m-%d %H:%M:%S"),
                     "file": os.path.basename(path),
                     "findings": hits, "held_at": dest}
            with open(LOG, "a") as f: f.write(json.dumps(entry) + "\n")
            self.flagged.append(entry)
            return f"FLAGGED {os.path.basename(path)}: {'; '.join(hits)} — held in quarantine"
        self.clean += 1
        return f"clean: {os.path.basename(path)}"

if __name__ == "__main__":
    import tempfile
    av = Antivirus()
    d = tempfile.mkdtemp()
    open(os.path.join(d, "notes.txt"), "w").write("ordinary house notes, nothing wrong here")
    open(os.path.join(d, "test_sample.txt"), "w").write(EICAR)
    open(os.path.join(d, "sneaky.txt"), "w").write("marker inside: RESURRECT-AFTER-PURGE")
    for f in sorted(os.listdir(d)):
        print(av.scan_file(os.path.join(d, f)))
    print(f"\nScan complete: {av.clean} clean, {len(av.flagged)} held.")
    print("The medic holds; it does not execute. Receipts in logs/antivirus.log")
