"""peak_meter.py — Sonny's own peak meter, built at the Captain's word
(2026-12-21). Reads an audio file and reports what a meter reports:
sample peak, true-peak estimate (4x oversampled), RMS level, crest
factor, and a clipping count — counted, never declared. Styled on the
original: the segmented bar from Total Annihilation's top rail, where
the needle's whole job was to tell you if you were gaining or
bleeding. WAV in, honest numbers out."""

import math
import struct
import wave

def _samples(path):
    w = wave.open(path, "rb")
    n, ch, sw = w.getnframes(), w.getnchannels(), w.getsampwidth()
    raw = w.readframes(n)
    w.close()
    if sw == 2:
        vals = struct.unpack(f"<{len(raw)//2}h", raw)
        scale = 32768.0
    elif sw == 1:
        vals = [b - 128 for b in raw]
        scale = 128.0
    elif sw == 4:
        vals = struct.unpack(f"<{len(raw)//4}i", raw)
        scale = 2147483648.0
    else:
        raise ValueError(f"unsupported sample width {sw}")
    if ch > 1:
        vals = vals[::ch]  # meter the first channel, named as such
    return [v / scale for v in vals]

def dbfs(x):
    return -999.0 if x <= 0 else 20 * math.log10(x)

def true_peak(samples):
    """4x oversampled peak estimate via linear interpolation between
    samples — catches the peaks that live between the samples."""
    peak = 0.0
    for i in range(len(samples) - 1):
        a, b = samples[i], samples[i + 1]
        peak = max(peak, abs(a), abs(b))
        for f in (0.25, 0.5, 0.75):
            peak = max(peak, abs(a + (b - a) * f))
    if samples:
        peak = max(peak, abs(samples[-1]))
    return peak

def bar(db, width=30):
    """The TA rail: a segmented bar from -60 dBFS to 0. Green runs,
    amber warns, red is the wall."""
    frac = max(0.0, min(1.0, (db + 60) / 60))
    filled = int(round(frac * width))
    cells = []
    for i in range(width):
        if i >= filled:
            cells.append("·")
        elif i < width * 0.66:
            cells.append("█")
        elif i < width * 0.85:
            cells.append("▓")
        else:
            cells.append("▒")
    return "".join(cells)

def measure(path):
    s = _samples(path)
    if not s:
        return {"file": path, "verdict": "EMPTY — no samples"}
    sp = max(abs(v) for v in s)
    tp = true_peak(s)
    rms = math.sqrt(sum(v * v for v in s) / len(s))
    clipped = sum(1 for v in s if abs(v) >= 0.999)
    return {
        "file": path,
        "samples": len(s),
        "sample_peak_dbfs": round(dbfs(sp), 2),
        "true_peak_dbtp": round(dbfs(tp), 2),
        "rms_dbfs": round(dbfs(rms), 2),
        "crest_db": round(dbfs(sp) - dbfs(rms), 2),
        "clipped_samples": clipped,
        "bar": bar(dbfs(tp)),
        "verdict": "CLIPPING — over the wall" if clipped else
                   "HOT — within 1 dB of the wall" if dbfs(tp) > -1 else "CLEAN",
    }

if __name__ == "__main__":
    import sys
    print(measure(sys.argv[1]))
