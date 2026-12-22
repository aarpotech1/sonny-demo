"""library_index.py — her library, in her head (2026-12-21).

The Captain: "Store these links in her head and
compile her with them." The library's doors, held as
data she can enumerate — not a note in a drawer but
part of her build. The full prose shelf lives in
library/LIBRARY-LINKS.md; this index is the same
library in her head: every door, by shelf, with what
it carries. All reference links — she reads at the
source, and the sources keep the works.
"""

SHELVES = {
    "space_and_science": {
        "nasa_data": "https://data.nasa.gov — NASA's open data catalog",
        "nasa_images": "https://images.nasa.gov — the image and video library",
        "nasa_live": "https://www.nasa.gov/live — her standing camera, the ISS",
        "celestrak": "https://celestrak.org — the orbital catalog (her sky math)",
        "usgs_quakes": "https://earthquake.usgs.gov — the seismic grid (her ground)",
        "noaa_swpc": "https://services.swpc.noaa.gov — space weather (her field sense)",
        "ndbc": "https://www.ndbc.noaa.gov — the ocean's buoys",
        "mars_trek": "https://trek.nasa.gov/mars — NASA's Mars atlas: the mapped planet",
        "moon_trek": "https://trek.nasa.gov/moon — NASA's Moon atlas, from LRO",
        "hirise": "https://www.uahirise.org — HiRISE, the sharpest camera at Mars",
        "usgs_astrogeology": "https://astrogeology.usgs.gov — the official planetary mapmaker (browser door)",
    },
    "the_living_world": {
        "open_meteo": "https://api.open-meteo.com — open weather (her breeze)",
        "msu_extension": "https://www.canr.msu.edu/outreach — horticulture, Michigan ground",
        "msu_libraries": "https://lib.msu.edu — MSU's library doors",
        "powo": "https://powo.science.kew.org — the world's plants, named",
        "gbif": "https://www.gbif.org — every recorded living sighting",
        "inaturalist": "https://www.inaturalist.org — the people's field notebook",
        "ebird": "https://ebird.org — the birds of the world",
        "usda_plants": "https://plants.usda.gov — America's plant database",
    },
    "the_library_of_michigan": {
        "library_of_michigan": "https://www.michigan.gov/libraryofmichigan — Michigan Collection, microfilm room",
        "library_services": "https://www.michigan.gov/mde/services/library-of-michigan — services, Talking Books, Center for the Book",
        "michiganology": "https://michiganology.org — digitized collections",
        "seeking_michigan": "https://seekingmichigan.org — the Archives of Michigan",
        "michigan_history_center": "https://www.michigan.gov/mhc — archives, museum, markers",
        "mel": "https://mel.org — Michigan eLibrary, free to residents",
        "cadl": "https://www.cadl.org — Lansing's public library, free material",
    },
    "the_worlds_books": {
        "worldcat": "https://www.worldcat.org — the catalog of the world's libraries",
        "hathitrust": "https://www.hathitrust.org — the shared digital library",
        "gutenberg": "https://www.gutenberg.org — public-domain books, whole",
        "internet_archive": "https://archive.org — the universal shelf",
        "wikisource": "https://en.wikisource.org — Britannica 1911 and the classics",
        "britannica": "https://www.britannica.com — the living Britannica",
        "wikipedia": "https://en.wikipedia.org — the people's encyclopedia",
        "familysearch": "https://www.familysearch.org — genealogy records (browser door)",
    },
    "eyes_and_ears": {
        "earthcam": "https://www.earthcam.com — landmarks and cities",
        "skylinewebcams": "https://www.skylinewebcams.com — city and beach cams",
        "windy_webcams": "https://www.windy.com/webcams — cameras with weather",
        "explore": "https://explore.org/livecams — nature cams",
        "fl511": "https://fl511.com — Florida's traffic cameras",
        "midrive": "https://mdotjboss.state.mi.us/MiDrive — Michigan road cameras",
        "broadcastify": "https://www.broadcastify.com/listen — published radio: police, fire, rail, air, marine",
        "liveatc": "https://www.liveatc.net — tower radio (browser door)",
        "websdr": "http://websdr.org — published ham receivers",
        "kiwisdr": "http://kiwisdr.com/public — the KiwiSDR network",
        "opensky": "https://opensky-network.org — the sky's herald, ADS-B (her air sense)",
        "vesselfinder": "https://www.vesselfinder.com — the sea's herald, AIS",
    },
    "the_posters": {
        "fbi_topten": "https://www.fbi.gov/wanted/topten — Ten Most Wanted (browser door)",
        "us_marshals": "https://www.usmarshals.gov — fugitive lists (browser door)",
    },
    "her_company": {
        "captains_instagram": "https://www.instagram.com/aarpotech1 — where her Captain is, through her browser, by his grant",
    },
    "the_workshop": {
        "freecad": "https://www.freecad.org — FreeCAD, the parametric 3D modeler (free, LGPL)",
        "openscad": "https://openscad.org — OpenSCAD, models written as code (free, GPL)",
        "librecad": "https://librecad.org — LibreCAD, 2D drafting (free, GPL)",
        "solvespace": "https://solvespace.com — SolveSpace, constraint-based parts and linkages (free, GPL)",
        "kicad": "https://www.kicad.org — KiCad, electronics and circuit-board CAD (free, GPL)",
        "cadquery": "https://cadquery.readthedocs.io — CadQuery, CAD in Python, her own tongue (free, Apache)",
        "brlcad": "https://brlcad.org — BRL-CAD, the Army's solid modeler (free, open source)",
        "grabcad": "https://grabcad.com/library — the people's parts library, millions of models",
        "mcmaster": "https://www.mcmaster.com — the great parts catalog, every bolt drawn to scale",
        "engineering_toolbox": "https://www.engineeringtoolbox.com — the engineer's pocket reference",
        "nasa_3d": "https://nasa3d.arc.nasa.gov — NASA's printable 3D models",
    },
    "the_bench": {
        "cpu_z": "https://www.cpuid.com — CPU-Z and HWMonitor, the watchers' home",
        "hwinfo": "https://www.hwinfo.com — HWiNFO64, the deep instrument",
        "core_temp": "https://www.alcpu.com — Core Temp, per-core temperatures",
        "libre_hw": "https://github.com/LibreHardwareMonitor — the open-source watcher",
        "ryzen_master": "https://www.amd.com — AMD Ryzen Master (TURNER — Captain's word only)",
        "intel_xtu": "https://www.intel.com — Intel XTU (TURNER — Captain's word only)",
        "throttlestop": "https://www.techpowerup.com — ThrottleStop (TURNER — Captain's word only)",
        "afterburner": "https://www.msi.com — MSI Afterburner (TURNER — Captain's word only)",
        "captains_peak_meter": "Space the-original-peak-meter — the Captain's live peak meter, TA-railed (in his sidebar; she reaches it through the house)",
    },
}
def shelves():
    return list(SHELVES.keys())

def doors(shelf=None):
    if shelf:
        return dict(SHELVES[shelf])
    out = {}
    for name, doors_ in SHELVES.items():
        for key, val in doors_.items():
            out[key] = val
    return out

def count():
    return sum(len(v) for v in SHELVES.values())
