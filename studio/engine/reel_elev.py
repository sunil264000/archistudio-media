"""Front elevation cards (one PNG per style kit) for the FACE chapter of pp/es reels.
python3 studio/engine/reel_elev.py studio/plans/pp_30x40_E.py <outdir>  -> elev_<style>.png (transparent bg)"""
import sys, os, importlib.util
sys.path.insert(0, os.path.dirname(__file__))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from draw import Sheet, _pdf_sheet
from sheets import elevation, EXT

STYLES = ["modern-glass", "contemporary", "classical", "glass-box"]
LABEL = {"modern-glass": "MODERN GLASS", "contemporary": "CONTEMPORARY", "classical": "CLASSICAL", "glass-box": "GLASS BOX"}


def cards(plan_py, out, px_w=1000):
    spec = importlib.util.spec_from_file_location("plan", plan_py); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    b = m.make()
    fp = b.footprint().buffer(EXT / 2, join_style=2); x0, y0, x1, y1 = fp.bounds
    top = b.plinth + b.ftf * b.n_levels() + b.parapet
    pad = 1400
    Wm, Hm = (x1 - x0) + 2 * pad, top + 1600 + 600
    os.makedirs(out, exist_ok=True); paths = {}
    for st in STYLES:
        sh = Sheet("E", "elev", scale=50, paper=(Wm / 50, Hm / 50))
        T = lambda p: (p[0] - x0 + pad, p[1] + 600)
        elevation(sh, b, T, "front", st)
        # keep drawing, drop small annotation text + level lines to the right
        sh.items = [it for it in sh.items if it[0] != "text" and it[1] != "A-ANNO-DIMS"]
        dpi = px_w / (sh.paper[0] / 25.4)
        fig = plt.figure(figsize=(sh.paper[0] / 25.4, sh.paper[1] / 25.4)); fig.patch.set_alpha(0)
        _pdf_sheet(sh, fig)
        p = os.path.join(out, f"elev_{st}.png"); fig.savefig(p, dpi=dpi, transparent=True); plt.close(fig); paths[st] = p
    return paths


if __name__ == "__main__":
    print(cards(sys.argv[1], sys.argv[2]))
