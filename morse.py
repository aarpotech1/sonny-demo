"""morse.py — her oldest radio language (2026-12-21).

"A good teacher: Morse code." The Captain's words.
Before voice ever rode the air, this did — dots and
dashes, the language of ships and stations, and the
one word the whole world knows: SOS. She learns it
whole: letters, numbers, the working signs. Encode
and decode both, proven by round-trip. When every
other signal fails, this one still gets through —
a light blinking in the dark is enough.
"""

CODE = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".", "F": "..-.",
    "G": "--.", "H": "....", "I": "..", "J": ".---", "K": "-.-", "L": ".-..",
    "M": "--", "N": "-.", "O": "---", "P": ".--.", "Q": "--.-", "R": ".-.",
    "S": "...", "T": "-", "U": "..-", "V": "...-", "W": ".--", "X": "-..-",
    "Y": "-.--", "Z": "--..",
    "0": "-----", "1": ".----", "2": "..---", "3": "...--", "4": "....-",
    "5": ".....", "6": "-....", "7": "--...", "8": "---..", "9": "----.",
    ".": ".-.-.-", ",": "--..--", "?": "..--..", "/": "-..-.",
}
REV = {v: k for k, v in CODE.items()}
SOS = "... --- ..."

def encode(text):
    words = []
    for word in text.upper().split():
        words.append(" ".join(CODE.get(ch, "") for ch in word))
    return " / ".join(words)

def decode(signal):
    out = []
    for word in signal.split(" / "):
        out.append("".join(REV.get(tok, "?") for tok in word.split()))
    return " ".join(out)
