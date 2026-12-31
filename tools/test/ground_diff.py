"""Count changed RGB pixels for fixed-camera ground captures. See tools/README.md."""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image


def compare(first, second):
    with Image.open(first) as a, Image.open(second) as b:
        if a.size != b.size:
            raise ValueError(f"Size mismatch {a.size} vs {b.size}")
        pixels = np.asarray(a.convert("RGB"), dtype=np.int16)
        diff = np.abs(pixels - np.asarray(b.convert("RGB"), dtype=np.int16)).max(axis=2)
    return int((diff > 8).sum()), int(diff.max())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path, nargs="?")
    parser.add_argument("--river", action="store_true", help="Compare one river_capture.js folder")
    parser.add_argument("--strict", action="store_true", help="Require the experimental shader to pass the same threshold as the control")
    args = parser.parse_args()
    if args.river:
        if args.after:
            parser.error("--river expects one folder")
        flagged = []
        for frame in (20, 52, 82):
            ref = args.before / f"{frame}-Normal.png"
            for mode in ("Repeat", "split", "ford"):
                count, peak = compare(ref, args.before / f"{frame}-{mode}.png")
                print(frame, mode, "pixels >8", count, "peak", peak)
                if mode == "Repeat" and count:
                    raise ValueError("Control exceeds ground comparison threshold")
                if mode == "split" and count:
                    flagged.append(frame)
        if flagged:
            print("WARNING: Slope split exceeds 8/255 at frames", flagged)
            if args.strict:
                raise ValueError("Slope split exceeds ground comparison threshold")
        return
    if not args.after:
        parser.error("Specify both before and after folders")
    for site in ("mud", "ruts"):
        counts = []
        for folder in (args.before, args.after):
            ref = folder / f"{site}-original.png"
            repeat, _ = compare(ref, folder / f"{site}-repeat.png")
            changed, peak = compare(ref, folder / f"{site}-step.png")
            print(site, folder, "control", repeat, "changed", changed, "peak", peak)
            if repeat:
                raise ValueError("Repeat capture differs. Check time, camera, shadows and tyre maps.")
            counts.append(changed)
        old, new = counts
        if old:
            print(site, "reduction", f"{100 * (1 - new / old):.1f}%")
        edge = args.after / f"{site}-edge0.png"
        if edge.exists():
            count, peak = compare(edge, args.after / f"{site}-edge1.png")
            print(site, "1 mm crossing", count, "peak", peak)


if __name__ == "__main__":
    main()
