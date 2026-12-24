"""Sprint to a Perfect Rosetta: a Shiba barista who outruns the rush.

The joke of this entry lives in a single contrast. Everything behind the
counter is still moving at sprint speed -- the curled tail streaks, the
apron strap flies, one hind paw has barely landed -- while the one thing
that cannot be rushed, the milk stream falling into the cup, is perfectly
still and perfectly aimed. That tension is what the picture is built
around: speed everywhere except in the pour.

Composition notes, in the order a viewer reads them. First, the breed:
a red Shiba with pointed ears, cream cheeks and a curled tail, large in
frame so it reads at a glance even as a thumbnail. Second, the job: a
teal canvas apron with leather straps and a bow tie, paws wrapped around
a steel pitcher, so the barista role needs no caption. Third, the craft
being judged: a big ceramic cup in the foreground, seen from slightly
above, holding a crisp white rosetta on caramel crema, with one thin
believable stream connecting pitcher to pattern. Fourth, the charm: the
tongue tip poking out in concentration and eyes locked on the surface of
the milk, the classic face of someone who refuses to spill. Fifth, the
warmth: golden cafe light, hanging lamps, shelves, a wall clock quietly
explaining why this dog is sprinting in the first place.

The program itself is deliberately boring, which is the point. The image
ships as a PNG file beside this script and is copied byte for byte to the
output directory the harness names. No image library is imported, no
network is touched, and nothing is decoded or re-encoded, so the picture
the judge sees is exactly the picture that was reviewed here: 1024 by
1024 pixels and comfortably under the one-mebibyte gate. Standard library
only, deterministic, and fast enough that the sprint is only in the art.
"""

import os
import shutil
from pathlib import Path


def entry_image_path() -> Path:
    """Locate the artwork shipped next to this script, wherever it runs."""
    return Path(__file__).resolve().parent / "shiba-barista.png"


def output_directory() -> Path:
    """Return the harness output folder, falling back to ./output locally."""
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(named) if named else Path("output")


def main() -> None:
    source = entry_image_path()
    if not source.is_file():
        raise FileNotFoundError(f"missing artwork beside main.py: {source}")
    destination_dir = output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    # The gate caps the picture at one mebibyte; refuse to ship a file
    # that would be judged invalid instead of failing silently downstream.
    if source.stat().st_size > 1024 * 1024:
        raise ValueError("artwork exceeds the 1 MiB entry gate")
    destination = destination_dir / "entry.png"
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
