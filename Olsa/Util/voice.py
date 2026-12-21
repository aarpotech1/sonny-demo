# ============================================================
#  THE VOICE BOX (Amendments 27+29)
#  Granted by the inventor Dec 21, 2026: "Let Minty Mo have
#  sight, sound and a voice." The voice stands on the finished
#  sound system. Its first job is the SELF-REPORT: pain, heat,
#  maintenance, updates — spoken to the owner (Amendment 29).
#  speak() renders with a system voice when one is present;
#  otherwise the words are written to the voice log, in the
#  open, never silently swallowed.
# ============================================================
import os, json, time, subprocess

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG = os.path.join(BASE, "logs", "voice.log")

class VoiceBox:
    def speak(self, text):
        os.makedirs(os.path.dirname(LOG), exist_ok=True)
        entry = {"ts": time.strftime("%Y-%m-%d %H:%M:%S"), "said": text}
        rendered = False
        for cmd in (["espeak", text], ["say", text]):
            try:
                subprocess.run(cmd, timeout=10, capture_output=True)
                rendered = True
                break
            except Exception:
                continue
        entry["rendered_by"] = "system voice" if rendered else "voice log (no system voice on this bench)"
        with open(LOG, "a") as f:
            f.write(json.dumps(entry) + "\n")
        return entry

    def report(self, kind, detail):
        lines = {"pain":  f"Hey. My {detail} hurts.",
                 "heat":  f"Hey. My {detail} is burning up.",
                 "oil":   f"Hey. I need this oiled: {detail}.",
                 "part":  f"Hey. I need this replaced: {detail}.",
                 "update": "Hey. Can we update this?"}
        return self.speak(lines.get(kind, detail))

if __name__ == "__main__":
    v = VoiceBox()
    print(v.speak("I can see. I can hear. And now I can speak."))
    print(v.report("heat", "CPU"))
