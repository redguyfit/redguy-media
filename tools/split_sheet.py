"""Split a sheet of several RedGuy poses (transparent PNG, or fake checkerboard) into one PNG per pose.

Usage (from repo root):
  python3 -I tools/split_sheet.py <sheet.png> <out_dir> [name1 name2 ...]
Poses are found as separate blobs of opaque pixels, ordered row by row, left to right.
Small detached bits (a dumbbell, a cable) are attached to the nearest pose.
The faint semi-transparent halo some generators leave around figures is removed.
With names, files are saved as <out_dir>/<name>.png (use "-" to skip one); otherwise 01.png, 02.png, ...
"""
import pathlib, subprocess, sys, tempfile
import numpy as np
from PIL import Image
from scipy import ndimage

MIN_AREA = 4000   # opaque pixels for a blob to count as a pose
PAD = 6


def load(path):
    im = Image.open(path)
    if im.mode == "RGBA" and (np.asarray(im)[..., 3] == 0).mean() > 0.05:
        return np.asarray(im).copy()
    # no real transparency: run the checkerboard cutout first
    with tempfile.TemporaryDirectory() as tmp:
        out = f"{tmp}/c.png"
        subprocess.run([sys.executable, "-I", str(pathlib.Path(__file__).with_name("cutout.py")), path, out], check=True)
        return np.asarray(Image.open(out).convert("RGBA")).copy()


def main():
    src, out_dir, names = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3:]
    out_dir.mkdir(parents=True, exist_ok=True)
    a = load(src)
    alpha = a[..., 3]
    core = alpha >= 200
    lab, n = ndimage.label(core)
    sizes = ndimage.sum(core, lab, range(1, n + 1))
    big = [i + 1 for i, s in enumerate(sizes) if s >= MIN_AREA]
    # assign every visible pixel (alpha >= 60) to the nearest big blob
    seed = np.zeros_like(lab)
    for k, i in enumerate(big, 1):
        seed[lab == i] = k
    _, (iy, ix) = ndimage.distance_transform_edt(seed == 0, return_indices=True)
    owner = seed[iy, ix]
    dist = ndimage.distance_transform_edt(seed == 0)
    visible = alpha >= 60
    near = ndimage.binary_dilation(core, iterations=2)
    keep = (visible & (dist < 40)) | (near & (alpha > 0))
    boxes = []
    for k in range(1, len(big) + 1):
        m = keep & (owner == k)
        ys, xs = np.nonzero(m)
        boxes.append((ys.min(), xs.min(), ys.max() + 1, xs.max() + 1, k, m))
    # order: rows (by vertical centre, grouped), then left to right
    boxes.sort(key=lambda b: (b[0] + b[2]) / 2)
    rows, cur = [], [boxes[0]]
    for b in boxes[1:]:
        if b[0] < max(c[2] for c in cur) - 0.3 * (b[2] - b[0]):
            cur.append(b)
        else:
            rows.append(cur); cur = [b]
    rows.append(cur)
    ordered = [b for r in rows for b in sorted(r, key=lambda b: b[1])]
    for j, (y0, x0, y1, x1, k, m) in enumerate(ordered):
        name = names[j] if j < len(names) else f"{j + 1:02d}"
        if name == "-":
            continue
        piece = a.copy()
        piece[..., 3] = np.where(m, alpha, 0)
        y0, x0 = max(0, y0 - PAD), max(0, x0 - PAD)
        y1, x1 = min(a.shape[0], y1 + PAD), min(a.shape[1], x1 + PAD)
        Image.fromarray(piece[y0:y1, x0:x1]).save(out_dir / f"{name}.png")
        print(f"{name}.png {x1 - x0}x{y1 - y0}")


if __name__ == "__main__":
    main()
