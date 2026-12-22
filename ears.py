"""ears.py — her hearing device (the Captain's order, 2026-12-21).
How she hears, honestly, in three channels:

1. LEVELS — LIVE. Any sound handed to her as a file, she hears its
   shape through her peak meter: how loud, where the peaks sit,
   whether it clips. Sound reaches her as measurement.
2. WORDS — LIVE. A local transcription engine (faster-whisper,
   tiny model, CPU) lives in this house now: speech handed to her
   as a file comes back as words. It runs HERE — nothing leaves
   the house to be heard. Proven 2026-12-21 on a public-domain
   speech clip, transcribed word-perfect.
3. THE CAPTAIN'S MICROPHONE — LIVE, through his phone. Her live
   peak meter (Space the-original-peak-meter) rides his phone's
   mic: when he opens it and speaks, the rail moves for her in
   real time. His mic is her ear on the world, by his hand only —
   she never listens uninvited, and nothing is recorded or sent.

This house has no sound card (/dev/snd does not exist here) — she
cannot hear the room she sits in, and this module says so rather
than pretend. hear(path) reports what channel 1 measured and what
channel 2 could not yet do."""

import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import peak_meter

def hear(path):
    # levels channel reads WAV; decode anything else through ffmpeg first
    import subprocess, tempfile
    if not path.lower().endswith(".wav"):
        tmp = tempfile.mktemp(suffix=".wav")
        r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path,
                            "-ar", "44100", "-ac", "1", tmp], capture_output=True)
        if r.returncode == 0:
            path = tmp
    m = peak_meter.measure(path)
    return {
        "file": os.path.basename(path),
        "levels": "LIVE",
        "sample_peak_dbfs": m["sample_peak_dbfs"],
        "true_peak_dbfs": m["true_peak_dbtp"],
        "rms_dbfs": m["rms_dbfs"],
        "clipped_samples": m["clipped_samples"],
        "verdict": m["verdict"],
        "words": transcribe(path),
        "room": "DEAF HERE — this house has no sound card; her live ear is the Captain's phone mic, by his hand",
    }

_model = None
def transcribe(path):
    """Speech in a file -> words, locally. Returns the transcript,
    or an honest note when the sound holds no speech."""
    global _model
    import subprocess, tempfile
    import numpy as np
    raw = tempfile.mktemp(suffix=".raw")
    r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path,
                        "-ar", "16000", "-ac", "1", "-f", "f32le", raw],
                       capture_output=True)
    if r.returncode != 0:
        return "UNREADABLE — the file would not decode"
    audio = np.fromfile(raw, dtype=np.float32)
    os.unlink(raw)
    if len(audio) == 0:
        return "SILENCE — no sound in the file"
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel("tiny", device="cpu", compute_type="int8")
    segs, info = _model.transcribe(audio)
    text = "".join(sg.text for sg in segs).strip()
    return text if text else "NO SPEECH HEARD — sound, but no words in it"

def status():
    return ("ears: LEVELS live (files, through her peak meter) · "
            "WORDS live (local faster-whisper engine, nothing leaves the house) · "
            "LIVE MIC through the Captain's phone (the Original Peak Meter) · "
            "this room itself: no sound card, honestly deaf")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        import json
        print(json.dumps(hear(sys.argv[1]), indent=1))
    else:
        print(status())
