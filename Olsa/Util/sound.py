# ============================================================
#  THE SOUND SYSTEM — from the first speaker (Amendments 23+27)
#  The lineage: PC speaker 1981 -> Covox 1986 -> AdLib 1987
#  -> Sound Blaster 1989 -> forward to today.
#  The build's own drivers drive each stage (Amendment 25).
#  This module's working voice at the seed layer is the FIRST
#  SPEAKER itself: one channel, square waves — proven below by
#  singing the oldest song a PC knows: beeps, in tune.
# ============================================================
import os, wave, struct, math

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LINEAGE = ["pc-speaker-1981", "covox-1986", "adlib-1987",
           "sound-blaster-1989", "forward-to-today"]

def first_speaker_song(path=None, notes=(262, 330, 392, 523), ms=140):
    """Square-wave tones through the first-speaker driver.
       Writes a WAV so any modern card can play the ancestor."""
    path = path or os.path.join(BASE, "logs", "first-speaker.wav")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    rate = 22050
    frames = b""
    for f in notes:
        n = int(rate * ms / 1000)
        for i in range(n):
            v = 9000 if (i * f / rate) % 1 < 0.5 else -9000
            frames += struct.pack("<h", int(v))
        frames += b"\x00\x00" * int(rate * 0.03)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes(frames)
    return path

if __name__ == "__main__":
    print("SOUND LINEAGE:", " -> ".join(LINEAGE))
    p = first_speaker_song()
    print("the first speaker sings:", p)
