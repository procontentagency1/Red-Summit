"""Inspect terrain-only captures from river_seam.js, with screen coordinates in pixels."""
from pathlib import Path
import sys
import json

import numpy as np
from PIL import Image

directory = Path(sys.argv[1])
info = json.loads((directory / "meta.json").read_text())
print(info)

def load(label, mode):
    with Image.open(directory / f"{label}-{mode}.png") as img:
        assert img.size == (1100, 494)
        return np.asarray(img.convert("RGB"), dtype=np.int16)[320:494, :340]

def masks(label):
    def colours(mode):
        red, green, _ = load(label, mode).transpose(2, 0, 1)
        return (red > 200) & (green < 30), (green > 200) & (red < 30)

    outer, detail = colours("both")
    _, near = colours("near")
    base, _ = colours("base")
    bare, plain = colours("noRelief")
    assert near.any() and base.any() and detail.any() and outer.any()
    assert not (detail & ~near).any()
    assert not (outer & ~base).any()
    # MSAA mixes red and green at edges. Count only pure pixels for ownership.
    rgb = load(label, "both")
    assert ((rgb[:, :, :2].sum(axis=2) > 0) == (near | base)).all()
    return dict(outer=outer, detail=detail, near=near, base=base, bare=bare, plain=plain,
                colour=load(label, "normal"))

data = {k: masks(k) for k in info["offsets"]}
print("ROI 340 x 174, x=0..339 y=320..493")
for label, m in data.items():
    common = m["near"] & m["base"]
    exposed = common & m["outer"]
    print(label, "gap", int((~m["near"] & ~m["base"]).sum()), "overlap", int(common.sum()),
          "base in front", int(exposed.sum()), "near wins with relief disabled", int((exposed & m["plain"]).sum()))
    if label=="start":
        for y in (350, 400, 450):
            for key in ("near","detail","plain"):
                v=m[key][y-320]
                pairs=np.flatnonzero(np.diff(np.r_[False,v,False])).reshape(-1,2)
                print(y,key,"[x0,x1)",pairs.tolist())

for first, second in (("start","repeat"),("start","step"),("before","after"),("start","stepZ"),("beforeZ","afterZ")):
    a,b=data[first],data[second]
    flip=(a["outer"]&b["detail"]) | (a["detail"]&b["outer"])
    inside=flip & a["near"] & b["near"]
    d=np.abs(a["colour"]-b["colour"]).max(axis=2)
    changed=d>8
    print(first,second,"flip",int(flip.sum()),"flip inside",int(inside.sum()),
          "RGB >8",int(changed.sum()),"RGB >8 on flip",int((flip&changed).sum()),"peak",int(d.max()))
    if second=="repeat":
        assert not flip.any() and not changed.any(), "Control unstable"
