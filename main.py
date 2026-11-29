"""Twenty-nine November 2026, folded into a single square of newsprint.

The picture this program delivers is a front-page collage: a globe at the
centre carries the date, 29 NOVEMBER 2026, and six illustrated panels are
pinned around it like cuttings from the day's papers. Top left, a cracked
Los Angeles coastline with a seismograph spike and a plane circling back:
a magnitude 5.0 quake off Manhattan Beach rattled the city, forced a
landing abort at LAX and set off dozens of aftershocks. Next, a schoolhouse
in Afghan foothills beside a collapsed shed and rescue workers: an
explosives-depot blast next to a school in Kunar province killed ten pupils
and injured about a hundred and ten more. Then two leaders at a table in
Jerusalem with an empty chair rotating between them: Netanyahu offered a
unity government with a rotating premiership, letting Eisenkot serve first.
Below, a long voter queue and a ballot box under Spanish flags: Spain voted
in a snap general election, Sanchez's Socialists against the PP and Vox.
Beside it, a crowded migrant boat in rough dusk seas caught in a rescue
ship's searchlight: at least fourteen people died on a boat bound for the
Canary Islands. Last, Chinese and North Korean flags over an empty summit
table and a December calendar: a Xi-Kim summit in China in early December
was floated. The program's only task is to hand over that picture exactly
as it was drawn, untouched, so the bytes that arrive are the bytes made.
Read together, the six panels are all about ground shifting under people:
the earth itself off California, a schoolyard in Kunar, a premiership
meant to rotate, an electorate deciding early, a boat at dusk, and a
summit that exists so far only as flags above an empty table.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(HERE, "entry.png")
EXPECTED_BYTES = 692923
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def collage_passes_inspection() -> bool:
    """True only when the neighbouring entry.png is the authored picture."""
    try:
        if os.path.getsize(SOURCE_PATH) != EXPECTED_BYTES:
            return False
        with open(SOURCE_PATH, "rb") as handle:
            return handle.read(len(PNG_SIGNATURE)) == PNG_SIGNATURE
    except OSError:
        return False


def choose_destination() -> str:
    """Where the collage should land, honouring overrides and fallbacks."""
    override = os.environ.get("ENTRY_OUTPUT_PATH")
    if override:
        return override
    preferred = os.path.join("/output", "entry.png")
    try:
        os.makedirs("/output", exist_ok=True)
        if os.access("/output", os.W_OK):
            return preferred
    except OSError:
        pass
    return os.path.join(".", "output", "entry.png")


def fingerprint_prefix(path: str) -> str:
    """First sixteen hex characters of the file's SHA-256 digest."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()[:16]


def deliver_collage() -> int:
    if not collage_passes_inspection():
        print(
            "entry.png beside main.py is missing, the wrong size, "
            "or not a PNG; refusing to deliver a substitute.",
            file=sys.stderr,
        )
        return 1
    destination_path = choose_destination()
    destination_dir = os.path.dirname(os.path.abspath(destination_path))
    os.makedirs(destination_dir, exist_ok=True)
    shutil.copyfile(SOURCE_PATH, destination_path)
    print(f"delivered {destination_path} sha256:{fingerprint_prefix(destination_path)}")
    return 0


if __name__ == "__main__":
    sys.exit(deliver_collage())
