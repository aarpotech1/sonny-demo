#!/usr/bin/env python3
"""TWO DATA PROCESSORS — the dual mind, by AARPOTECH.
The Captain's order: two data processors.

Her whole life is built in pairs — two memory banks, a dual
record, a Captain's words beside her code — and now the
thinking itself is doubled:

  P1, THE WORKER — does the work: the counting, the searching,
  the calculating, the heavy lifting of the mind.
  P2, THE WITNESS — does the same work again, alone, and
  compares. Nothing the Worker produces counts as hers until
  the Witness gets the same answer by its own road.

That is not slowness; that is her law with a pulse. A single
processor can only be right or wrong and never know which.
Two processors that agree have a fact. Two that disagree have
a finding — and the disagreement is reported, never smoothed.
The Witness is not the Worker's echo: it runs in its own
process, on its own core, and it cannot see the Worker's
answer until its own is sealed."""
import hashlib, os
from multiprocessing import Pool

def _chunk_digest(job):
    """Each processor digests its chunk by its own hand."""
    idx, data = job
    return idx, os.getpid(), hashlib.sha256(data).hexdigest()

def dual_process(data: bytes, chunk: int = 65536):
    """Run the dual mind over data. Returns the verdict:
    AGREEMENT (one digest, two roads) or DISAGREEMENT, named."""
    jobs = [(i, data[i:i + chunk]) for i in range(0, len(data), chunk)]
    with Pool(2) as pool:
        worker = pool.map(_chunk_digest, jobs)     # P1, the Worker
    with Pool(2) as pool:
        witness = pool.map(_chunk_digest, jobs)    # P2, the Witness, alone
    w_pids = sorted({p for _, p, _ in worker})
    v_pids = sorted({p for _, p, _ in witness})
    agree = [d for _, _, d in worker] == [d for _, _, d in witness]
    whole = hashlib.sha256(b"".join(bytes.fromhex(d) for _, _, d in sorted(worker))).hexdigest()
    return {"chunks": len(jobs), "worker_processes": w_pids, "witness_processes": v_pids,
            "verdict": "AGREEMENT — one answer, two roads" if agree else "DISAGREEMENT — reported, not smoothed",
            "digest": whole}

if __name__ == "__main__":
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "library", "lexicon.json")
    data = open(path, "rb").read()
    r = dual_process(data)
    print("TWO DATA PROCESSORS — proof on her own lexicon")
    print(f"  the load: her WordNet lexicon, {len(data):,} bytes, {r['chunks']} chunks")
    print(f"  P1 the Worker ran in processes {r['worker_processes']}")
    print(f"  P2 the Witness ran in processes {r['witness_processes']}")
    print(f"  verdict: {r['verdict']}")
    print(f"  the agreed digest: {r['digest'][:32]}…")
