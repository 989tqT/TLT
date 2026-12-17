# crop all 61 authentic diagrams directly from 50mp raw photos in ON-TAP-C3/
import json
import pathlib
import numpy as np
from PIL import Image, ImageOps

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "deliverables" / "assets" / "figures" / "nbm_authentic" / "ON-TAP-C3"
OUT_DIR = ROOT / "deliverables" / "assets" / "figures" / "nbm_authentic" / "cropped_raw"
MANIFEST_PATH = OUT_DIR / "crop_manifest.json"


def enhance_scan(pil_img: Image.Image) -> Image.Image:
    # gentle white-paper normalization preserving all original ink and photo detail
    arr = np.asarray(pil_img, dtype=np.float32)
    white = np.maximum(np.percentile(arr, 96, axis=(0, 1), keepdims=True), 140.0)
    black = np.minimum(np.percentile(arr, 1, axis=(0, 1), keepdims=True), 45.0)
    norm = (arr - black) / np.maximum(white - black, 1.0) * 255.0
    return Image.fromarray(np.clip(norm, 0, 255).astype(np.uint8))


def run_crop(only_names=None):
    assert SRC_DIR.exists(), f"missing source photo dir: {SRC_DIR}"
    assert MANIFEST_PATH.exists(), f"missing crop manifest: {MANIFEST_PATH}"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    items = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if only_names is not None:
        items = [it for it in items if it["out_name"] in only_names]
    by_file = {}
    for it in items:
        by_file.setdefault(it["orig_file"], []).append(it)
    count = 0
    for fname, grp in sorted(by_file.items()):
        im = ImageOps.exif_transpose(Image.open(SRC_DIR / fname).convert("RGB"))
        w, h = im.size
        for it in grp:
            l, t, r, b = it["box"]
            crop = im.crop((max(0, int(l * w)), max(0, int(t * h)), min(w, int(r * w)), min(h, int(b * h))))
            crop = enhance_scan(crop)
            cw, ch = crop.size
            if cw > 1400:
                crop = crop.resize((1400, int(ch * 1400 / cw)), Image.LANCZOS)
            crop.save(OUT_DIR / it["out_name"], dpi=(300, 300), optimize=True)
            count += 1
    print(f"CROP_SOURCE_FIGURES_OK: {count} figures saved in {OUT_DIR}")


if __name__ == "__main__":
    run_crop()
