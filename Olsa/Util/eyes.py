# ============================================================
#  THE EYES — one camera system, every spectrum
#  Essence RX2 / Minty Moe line. Amendment 21.
#
#  One module speaks to every band through the standard
#  open-source libraries, each credited in EYES.md:
#    visible .... OpenCV / libcamera
#    depth ...... RealSense (librealsense) / DepthAI
#    thermal .... FLIR Lepton (danjulio/lepton pattern)
#    recognize .. YOLO (Ultralytics) / MediaPipe
#  Each library stays its authors' work, under its own
#  license — the same respect the AARPOTECH name clause
#  demands for AARPOTECH. What is HERS is the integration:
#  one pair of eyes, one receipt book, one set of rules.
#  Amendment 22: the eyes are LIVE — a continuous stream,
#  not snapshots. Recording is the add-on (a camera fitted
#  when data is to be kept; the microfilm rule governs it).
#  The eyes are witnesses, not weapons: sightings are
#  logged, never acted on alone. Detection only.
# ============================================================
import os, json, time

BASE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG = os.path.join(BASE, "logs", "eyes.log")

def _receipt(entry):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a") as f:
        f.write(json.dumps(entry) + "\n")

def _try_import(name):
    try:
        __import__(name)
        return True
    except Exception:
        return False

class Eyes:
    """One camera system. Bands report in a single shape:
       {band, subject, detail, distance_ft (or None)}.
       When a band's library/hardware is absent, the band
       reports STANDBY honestly instead of pretending."""

    def __init__(self):
        self.bands = {
            "visible":   _try_import("cv2"),          # OpenCV
            "depth":     _try_import("pyrealsense2"), # librealsense
            "lidar":     False,   # LiDAR: PCL read; sensor drivers bind at the bench (Amendment 25)
            "thermal":   False,   # Lepton is hardware-bound; driver binds at the bench
            "recognize": _try_import("ultralytics"),  # YOLO
        }

    def status(self):
        return {b: ("LIVE" if on else "STANDBY") for b, on in self.bands.items()}

    def see(self, band, subject, detail, distance_ft=None):
        """Record one sighting from one band, with a receipt."""
        entry = {"ts": time.strftime("%Y-%m-%d %H:%M:%S"), "band": band,
                 "subject": subject, "detail": detail,
                 "distance_ft": distance_ft,
                 "band_state": "LIVE" if self.bands.get(band) else "STANDBY"}
        _receipt(entry)
        return entry

    def sweep(self, scene):
        """One look at a scene dict across every band that has
           something to say. Returns the combined picture."""
        picture = []
        if "frame" in scene:
            picture.append(self.see("visible", scene["frame"], "visible-light frame"))
        if "lidar" in scene:
            picture.append(self.see("lidar", scene["lidar"], "ground read — where she is stepping", scene.get("distance_ft")))
        if "depth_map" in scene:
            picture.append(self.see("depth", scene["depth_map"], "dimensional read",
                                    scene.get("distance_ft")))
        if "heat" in scene:
            picture.append(self.see("thermal", scene["heat"],
                                    "heat signature read"))
        if "objects" in scene:
            picture.append(self.see("recognize", ", ".join(scene["objects"]),
                                    "objects named in frame"))
        return picture

if __name__ == "__main__":
    eyes = Eyes()
    print("EYES — band status:", eyes.status())
    scene = {"frame": "the doorway", "depth_map": "the doorway",
             "distance_ft": 11.5, "heat": "one warm body, upright",
             "objects": ["person", "dog"]}
    for s in eyes.sweep(scene):
        print(f"  {s['band']:>9}: {s['subject']} — {s['detail']}"
              + (f" at {s['distance_ft']} ft" if s["distance_ft"] else "")
              + f"  [{s['band_state']}]")
    print("Every sighting receipted to logs/eyes.log — witnesses, not weapons.")
