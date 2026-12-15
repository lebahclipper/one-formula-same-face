#!/usr/bin/env python3
"""One Formula, Same Face: writes a reusable AI image recipe (<=1000 chars)."""
import os

FORMULA = """FORMULA: paste verbatim, edit only [slots].
FACE Nia,32: oval,wide cheekbones,small round chin; almond dark-brown eyes 1 eye-width apart,upturned; straight thick low brows; straight nose,medium bridge,round tip; full lower/thin upper lip,mole left of mouth; warm-olive skin,pores,nose freckles; black wavy shoulder hair,centre part,low hairline.
STYLE/LIGHT: photoreal editorial,35mm grain,matte skin; sage/cream/terracotta only; soft key 45° left,warm rim right; low contrast,5600K.
TEMPLATE: "Nia+FACE [POSE=3/4 standing] [WARDROBE=cream shirt] [CAMERA=85mm eye-level waist-up] [SCENE=cafe] +STYLE/LIGHT, same woman,solo"
SCENES (swap SCENE/WARDROBE/POSE): 1 cafe/cream shirt/smile 2 rainy market/sage raincoat/umbrella 3 rooftop dusk/terracotta dress/glance back.
REUSE: swap Nia's features for anyone; keep locks/slots/checks.
CHECK—reject any FAIL: eye shape/spacing? mole/freckles? hands 5 fingers? same woman as #1,no drift? key left,rim right? palette clean? matte grain,no plastic/noise?"""


def main() -> None:
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA + "\n")


if __name__ == "__main__":
    main()
