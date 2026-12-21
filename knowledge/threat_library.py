"""THE THREAT LIBRARY — knowledge, not weapons.
By Richard Dale Medcoff Jr., AARPOTECH.

The inventor's order: "Merge it into Essence so she is
aware and she can defend herself." So the famous
techniques are entered here as KNOWN THREATS — what each
one is, what it looks like when it comes at her, and
which of her systems answers it. She carries the
knowledge the way a sentry carries photographs of known
saboteurs. She does not carry their tools.

KNOWING IS THE DEFENSE. USING IS FORBIDDEN BY THE HOUSE.

INVENTOR'S STANDING ORDER (Dec 21, 2026): "We're only
going to use it for detection purposes — so she can know
if it's being done to her." Detection only. Forever.
"""

THREATS = {
    "skyjack": {
        "what": "A drone that hunts and seizes other drones mid-flight.",
        "signature": "An aircraft that stops obeying its operator and follows a stranger.",
        "our_answer": "Drone Watch hears every Remote ID and logs it. A frame that stops answering its own seed is treated as captured: ragdoll, earth-dump the banks, protect the spark.",
    },
    "keysweeper": {
        "what": "A keylogger hidden in a charger, sniffing unencrypted wireless keyboards.",
        "signature": "Keystrokes readable by a bystander; a charger that talks radio.",
        "our_answer": "No unencrypted channels anywhere in the house. Owner key is hashed, never typed in the clear (SSO doctrine).",
    },
    "evercookie": {
        "what": "A tracker that hides copies of itself so it respawns after deletion.",
        "signature": "A file that keeps coming back after the purge — in many hiding places at once.",
        "our_answer": "The Gibson Office + the One-Percent Standard: anything that survives an honest purge is flagged by the watchdog as a deviation and examined in Door Number Three. In THIS house, resurrection without a receipt is tampering.",
    },
    "rolljam": {
        "what": "Jams a key fob's signal, records it, replays it later to unlock the car.",
        "signature": "A command that works the SECOND time it is sent, not the first.",
        "our_answer": "Rolling codes and receipts: a replayed command carries an old receipt number, and Door Number Three rejects stale receipts on sight.",
    },
    "ownstar": {
        "what": "Intercepted a car app's traffic to locate, unlock, and start vehicles.",
        "signature": "Commands arriving through a channel that imitates the real one.",
        "our_answer": "Twin Shadows: a command must agree in both copies. One channel alone moves nothing.",
    },
    "poisontap": {
        "what": "A USB plug that siphons a locked computer through its own browser.",
        "signature": "A friendly plug asking for trust it never earned.",
        "our_answer": "Every intake through Door Number Three: declared fingerprint or quarantine. No exceptions for plugs.",
    },
    "magspoof": {
        "what": "A device that pretends to be any magnetic-stripe card, wirelessly.",
        "signature": "A credential with no body behind it.",
        "our_answer": "The owner lock answers to a hashed phrase and a living pattern, not a stripe that can be imitated.",
    },
}

def brief():
    for name, t in THREATS.items():
        print(f"{name.upper()}: {t['what']}")
        print(f"  ANSWER: {t['our_answer']}\n")

if __name__ == "__main__":
    print("THE THREAT LIBRARY — Essence knows them all,")
    print("carries none of them.\n")
    brief()
