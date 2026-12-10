"""EXR (Combined + Depth) -> RGB numpy frame with ink edge pass (Sobel on depth + colour), per EDITOR.md 7."""
import numpy as np, OpenEXR


def load_exr(path):
    with OpenEXR.File(path) as f:
        parts = f.parts
        ch = {}
        for p in parts:
            for k, v in p.channels.items(): ch[k] = v.pixels
    def find(sfx):
        for k in ch:
            if k.endswith(sfx): return ch[k]
        raise KeyError(sfx + " not in " + ",".join(ch))
    rgb = None
    for k in ch:
        if k.lower().endswith("combined") or k.lower().endswith("combined.rgba") or k.lower().endswith("combined.rgb"):
            rgb = ch[k][..., :3]
    if rgb is None:
        rgb = np.dstack([find("Combined.R"), find("Combined.G"), find("Combined.B")])
    try:
        z = find("Depth.Z")
        if z.ndim == 3: z = z[..., 0]
    except KeyError:
        z = [ch[k] for k in ch if "depth" in k.lower()][0]
        if z.ndim == 3: z = z[..., 0]
    return np.asarray(rgb, np.float32), np.asarray(z, np.float32)


def srgb(lin):
    lin = np.clip(lin, 0, 1)
    return np.where(lin <= 0.0031308, lin * 12.92, 1.055 * np.power(lin, 1 / 2.4) - 0.055)


def sobel(a):
    p = np.pad(a, 1, mode="edge")
    gx = (p[:-2, 2:] + 2 * p[1:-1, 2:] + p[2:, 2:]) - (p[:-2, :-2] + 2 * p[1:-1, :-2] + p[2:, :-2])
    gy = (p[2:, :-2] + 2 * p[2:, 1:-1] + p[2:, 2:]) - (p[:-2, :-2] + 2 * p[:-2, 1:-1] + p[:-2, 2:])
    return np.hypot(gx, gy)


def frame(path, ink=(0x2B, 0x28, 0x24), ink_a=0.62, zthr=0.06, cthr=0.035):
    rgb, z = load_exr(path)
    c = srgb(rgb)
    z = np.where(z > 1e4, 1e4, z)
    # depth: second-derivative-ish (sobel of depth, normalised by local depth slope) -> silhouettes & creases
    gz = sobel(z)
    lap = np.abs(np.pad(z, 1, mode="edge")[1:-1, 2:] + np.pad(z, 1, mode="edge")[1:-1, :-2] + np.pad(z, 1, mode="edge")[2:, 1:-1] + np.pad(z, 1, mode="edge")[:-2, 1:-1] - 4 * z)
    ez = np.clip((lap - zthr) / zthr, 0, 1)
    lum = c @ np.array([0.299, 0.587, 0.114], np.float32)
    ec = np.clip((sobel(lum) - cthr) / cthr, 0, 1)
    e = np.maximum(ez, ec)
    # thicken ~2 px
    e = np.maximum.reduce([e, np.roll(e, 1, 0), np.roll(e, 1, 1)])
    a = (e * ink_a)[..., None]
    out = c * (1 - a) + np.array(ink, np.float32)[None, None] / 255 * a
    return (np.clip(out, 0, 1) * 255 + 0.5).astype(np.uint8)
