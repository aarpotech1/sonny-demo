"""Olsa.Util.chamber — Door Number Three: the Hyperbaric Chamber.

Design: DESIGN-SPEC, "Door Number Three — The Hyperbaric Chamber"
and "The Third Defense — The Reasoning Store" (Dec 21, 2026).

How a transaction moves through the door:

  1. TRANSIT   Incoming data runs on one side only while the
               handshake is live. It is viable in transit and
               nowhere else.
  2. RECEIPT   Every transaction is receipted the moment it
               lands: timestamp, label, SHA-256, outcome.
               Receipts are append-only and are kept behind
               Door Number Three.
  3. SHADOW    On completion the payload is shadow-copied to
               both twins (Phantom Technology). The twins must
               agree, byte for byte, or the copy does not stand.
  4. CHAMBER   Anything that deviates from script — a payload
               whose hash does not match its declared hash — is
               NOT admitted. It is held in the chamber, under
               pressure, for examination, and its receipt is
               marked QUARANTINED.
  5. REASONING Admitted new information is filed in the
               Reasoning Store: its own storage area, outside
               the shadow cycle, never copied over.

Runtime vault (receipts, twins, quarantine, reasoning store)
lives under door3/ at the build root — records, not code, so
it stands outside the GENESIS manifest like the logs do.
"""

import hashlib
import json
import os
import time

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VAULT = os.path.join(BASE, "door3")
RECEIPTS = os.path.join(VAULT, "receipts.log")
TWIN_A = os.path.join(VAULT, "twin_a.store")
TWIN_B = os.path.join(VAULT, "twin_b.store")
QUARANTINE = os.path.join(VAULT, "quarantine")
REASONING = os.path.join(VAULT, "reasoning")


def _ensure():
    os.makedirs(QUARANTINE, exist_ok=True)
    os.makedirs(REASONING, exist_ok=True)


def _receipt(label, digest, outcome):
    _ensure()
    line = json.dumps({
        "ts": time.strftime("%Y-%m-%d %H:%M:%S"),
        "label": label,
        "sha256": digest,
        "outcome": outcome,
    })
    with open(RECEIPTS, "a", encoding="utf-8") as fh:
        fh.write(line + "\n")
    return line


def _shadow_copy(digest, payload):
    """Phantom Technology: both twins take the copy; they must agree."""
    for path in (TWIN_A, TWIN_B):
        with open(path, "ab") as fh:
            fh.write(digest.encode() + b" " + payload + b"\n")
    with open(TWIN_A, "rb") as fh:
        a = fh.read()
    with open(TWIN_B, "rb") as fh:
        b = fh.read()
    return a == b


def intake(label, payload, declared_sha256=None):
    """Run one transaction through Door Number Three.

    payload: bytes. declared_sha256: the hash the sender declares;
    a mismatch is a deviation from script and is quarantined.
    Returns the receipt dict.
    """
    _ensure()
    digest = hashlib.sha256(payload).hexdigest()

    # Deviation check — the chamber examines before anything is admitted.
    if declared_sha256 is not None and declared_sha256 != digest:
        stamp = time.strftime("%Y%m%d-%H%M%S")
        with open(os.path.join(QUARANTINE, f"{stamp}-{label}.bin"), "wb") as fh:
            fh.write(payload)
        _receipt(label, digest, "QUARANTINED — deviation from script, held for examination")
        return {"label": label, "sha256": digest, "outcome": "QUARANTINED"}

    # Shadow copy on completion — the twins must agree.
    if not _shadow_copy(digest, payload):
        _receipt(label, digest, "REJECTED — twin divergence on shadow copy")
        return {"label": label, "sha256": digest, "outcome": "REJECTED"}

    # Admitted: new information is filed in the Reasoning Store,
    # its own area, outside the shadow cycle, never copied over.
    stamp = time.strftime("%Y%m%d-%H%M%S")
    with open(os.path.join(REASONING, f"{stamp}-{label}.bin"), "wb") as fh:
        fh.write(payload)
    _receipt(label, digest, "ADMITTED — shadow-copied, filed in the Reasoning Store")
    return {"label": label, "sha256": digest, "outcome": "ADMITTED"}


def receipts():
    if not os.path.exists(RECEIPTS):
        return []
    with open(RECEIPTS, encoding="utf-8") as fh:
        return [json.loads(l) for l in fh if l.strip()]


if __name__ == "__main__":
    good = b"Minty Moe transaction: all is in order."
    print(intake("clean-transaction", good, hashlib.sha256(good).hexdigest()))
    forged = b"payload that is not what it claims to be"
    print(intake("suspect-transaction", forged, hashlib.sha256(b"a different payload").hexdigest()))
    print(f"Receipts kept behind Door Number Three: {len(receipts())}")
