"""Sheet primitives with two backends (ezdxf DXF in model space, matplotlib PDF) so the DXF and PDF never drift apart."""
import math
import ezdxf
from ezdxf.enums import TextEntityAlignment
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as MPoly, Circle, Arc
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib import font_manager

for f in ("/usr/share/fonts/opentype/inter/Inter-Regular.otf", "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
          "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"):
    try: font_manager.fontManager.addfont(f)
    except Exception: pass
FONT = "Inter"

BRAND = "The Arch Studio"
TB_LINE = "The Arch Studio · Concept design"
WATERMARK = "CONCEPT – NOT FOR CONSTRUCTION OR SANCTION"

# layer: (ACI colour, lineweight 1/100 mm, pdf rgb, pdf lw pt, linetype)
LAYERS = {
    "A-WALL": (7, 50, "#2B2824", 0.9, "CONTINUOUS"), "A-WALL-PATT": (8, 0, "#2B2824", 0, "CONTINUOUS"),
    "A-DOOR": (3, 25, "#2B2824", 0.35, "CONTINUOUS"), "A-GLAZ": (4, 18, "#2F7DE1", 0.35, "CONTINUOUS"),
    "A-FURN": (8, 13, "#8C857A", 0.25, "CONTINUOUS"), "A-FLOR": (8, 13, "#8C857A", 0.2, "CONTINUOUS"),
    "A-ANNO-TEXT": (7, 18, "#2B2824", 0.3, "CONTINUOUS"), "A-ANNO-DIMS": (1, 13, "#2B2824", 0.25, "CONTINUOUS"),
    "A-AREA": (6, 13, "#8C857A", 0.25, "CONTINUOUS"), "A-OVHD": (8, 13, "#8C857A", 0.25, "DASHED"),
    "L-SITE": (7, 50, "#2B2824", 0.8, "CONTINUOUS"), "L-SETB": (1, 18, "#C8553D", 0.4, "DASHED"),
    "L-ROAD": (8, 18, "#8C857A", 0.3, "CONTINUOUS"), "L-CWAL": (7, 35, "#2B2824", 0.6, "CONTINUOUS"),
    "A-VAST": (30, 18, "#C8553D", 0.4, "CONTINUOUS"), "A-VAST-TEXT": (30, 18, "#C8553D", 0.3, "CONTINUOUS"),
    "S-COLS": (1, 35, "#B5523B", 0.6, "CONTINUOUS"), "S-BEAM": (1, 18, "#B5523B", 0.3, "DASHED"),
    "S-FOOT": (1, 18, "#B5523B", 0.3, "DASHED"), "A-STAIR": (2, 25, "#2B2824", 0.35, "CONTINUOUS"),
    "A-PARK": (8, 18, "#8C857A", 0.3, "DASHED"), "A-RAMP": (2, 25, "#2B2824", 0.35, "CONTINUOUS"),
    "P-SUMP": (5, 25, "#2F7DE1", 0.4, "CONTINUOUS"), "P-SEPT": (34, 25, "#8C6A4F", 0.4, "CONTINUOUS"),
    "P-OHT": (5, 25, "#2F7DE1", 0.4, "CONTINUOUS"), "A-ROOF": (7, 35, "#2B2824", 0.5, "CONTINUOUS"),
    "A-BALC": (7, 25, "#2B2824", 0.35, "CONTINUOUS"), "A-SECT": (7, 50, "#2B2824", 0.8, "CONTINUOUS"),
    "A-SECT-PATT": (8, 0, "#2B2824", 0, "CONTINUOUS"), "A-ELEV": (7, 25, "#2B2824", 0.45, "CONTINUOUS"),
    "A-ELEV-GLAS": (4, 18, "#5E8FA8", 0.3, "CONTINUOUS"), "A-ELEV-CLAD": (32, 18, "#9C6B43", 0.3, "CONTINUOUS"),
    "A-ELEV-FINS": (8, 25, "#2B2824", 0.4, "CONTINUOUS"), "A-SOLR": (5, 13, "#2F7DE1", 0.25, "CONTINUOUS"),
    "A-TTLB": (7, 35, "#2B2824", 0.6, "CONTINUOUS"), "A-TTLB-TEXT": (7, 18, "#2B2824", 0.3, "CONTINUOUS"),
    "A-WMRK": (9, 0, "#C8553D", 0.3, "CONTINUOUS"), "A-NRTH": (7, 25, "#2B2824", 0.4, "CONTINUOUS"),
    "A-GRID": (8, 13, "#B5523B", 0.2, "DASHDOT"),
}


class Sheet:
    def __init__(self, code, title, scale=50, paper=(594, 420)):
        self.code, self.title, self.scale, self.paper = code, title, scale, paper
        self.items = []
        self.W, self.H = paper[0] * scale, paper[1] * scale   # model extents of the sheet frame

    def ph(self, mm): return mm * self.scale  # paper mm -> model mm
    def line(self, a, b, L): self.items.append(("line", L, a, b))
    def poly(self, pts, L, closed=True, fill=None, alpha=1.0): self.items.append(("poly", L, list(pts), closed, fill, alpha))
    def rect(self, x0, y0, x1, y1, L, fill=None, alpha=1.0): self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], L, True, fill, alpha)
    def text(self, x, y, s, h, L="A-ANNO-TEXT", align="BL", rot=0, bold=False, color=None):
        self.items.append(("text", L, x, y, s, h, align, rot, bold, color))
    def circle(self, c, r, L, fill=None): self.items.append(("circle", L, c, r, fill))
    def arc(self, c, r, a0, a1, L): self.items.append(("arc", L, c, r, a0, a1))
    def dim(self, a, b, off, L="A-ANNO-DIMS", txt=None):
        """Aligned dimension a->b offset `off` (model mm, + = left of a->b)."""
        self.items.append(("dim", L, a, b, off, txt))

    # ---------------------------------------------------------- frame + title block + watermark
    def frame(self, sub="", sheet_no="", total=""):
        s = self.ph; W, H = self.W, self.H
        self.rect(s(10), s(10), W - s(10), H - s(10), "A-TTLB")
        x0, y0 = W - s(10) - s(190), s(10)
        self.rect(x0, y0, W - s(10), y0 + s(62), "A-TTLB")
        self.line((x0, y0 + s(44)), (W - s(10), y0 + s(44)), "A-TTLB")
        self.line((x0, y0 + s(20)), (W - s(10), y0 + s(20)), "A-TTLB")
        self.line((x0 + s(120), y0), (x0 + s(120), y0 + s(20)), "A-TTLB")
        self.text(x0 + s(4), y0 + s(52), "THE ARCH STUDIO", s(6), "A-TTLB-TEXT", bold=True)
        self.text(x0 + s(4), y0 + s(47), TB_LINE + " · @the.arch_studio_", s(2.6), "A-TTLB-TEXT")
        self.text(x0 + s(4), y0 + s(36), f"{self.code}  {self.title}", s(4.2), "A-TTLB-TEXT", bold=True)
        self.text(x0 + s(4), y0 + s(29), sub, s(2.6), "A-TTLB-TEXT")
        self.text(x0 + s(4), y0 + s(23.5), "Generic setbacks assumed - check local bye-laws. All dims in mm unless noted.", s(2.2), "A-TTLB-TEXT")
        self.text(x0 + s(4), y0 + s(12), f"SCALE 1:{self.scale} @ {'A1' if self.paper[0] > 700 else 'A2'}", s(3), "A-TTLB-TEXT")
        self.text(x0 + s(4), y0 + s(5), "CONCEPT DESIGN · NOT A CLIENT PROJECT", s(2.6), "A-TTLB-TEXT", color="#C8553D")
        self.text(x0 + s(124), y0 + s(12), f"SHEET {sheet_no}/{total}", s(3), "A-TTLB-TEXT")
        self.text(x0 + s(124), y0 + s(5), "REV 0 · 2026-12", s(2.6), "A-TTLB-TEXT")
        # watermark across the sheet + a strip at the top
        self.text(W / 2, H / 2, WATERMARK, s(13), "A-WMRK", align="MC", rot=math.degrees(math.atan2(H, W)) * 0.75)
        self.text(s(14), H - s(16), WATERMARK, s(4), "A-WMRK")

    # ---------------------------------------------------------- north arrow + scale bar
    def north(self, x, y, deg, size_mm=14):
        s = self.ph; r = s(size_mm) / 2
        self.circle((x, y), r, "A-NRTH")
        a = math.radians(deg)
        tip = (x + r * 1.15 * math.cos(a), y + r * 1.15 * math.sin(a))
        l = (x + r * 0.5 * math.cos(a + 2.5), y + r * 0.5 * math.sin(a + 2.5))
        rr = (x + r * 0.5 * math.cos(a - 2.5), y + r * 0.5 * math.sin(a - 2.5))
        self.poly([tip, l, (x, y), rr], "A-NRTH", fill="#2B2824")
        self.text(x + r * 1.6 * math.cos(a), y + r * 1.6 * math.sin(a), "N", s(4), "A-NRTH", align="MC", bold=True)

    def scalebar(self, x, y, metres=5):
        s = self.ph; step = 1000
        for i in range(metres):
            self.rect(x + i * step, y, x + (i + 1) * step, y + s(1.6), "A-ANNO-TEXT", fill="#2B2824" if i % 2 == 0 else None)
            self.text(x + i * step, y - s(4), str(i), s(2.2), align="BC")
        self.text(x + metres * step, y - s(4), f"{metres} m", s(2.2), align="BC")


# ====================================================================== DXF backend
def to_dxf(sheets, path, gap=6000):
    doc = ezdxf.new("R2018", setup=True)
    doc.units = ezdxf.units.MM
    doc.header["$INSUNITS"] = 4
    for name, (aci, lw, rgb, _, lt) in LAYERS.items():
        if name not in doc.layers:
            l = doc.layers.add(name, color=aci)
            l.dxf.lineweight = lw if lw else -3
            if lt in ("DASHED", "DASHDOT") and lt in doc.linetypes: l.dxf.linetype = lt
    if "Inter" not in doc.styles: doc.styles.add("TAS", font="arial.ttf")
    msp = doc.modelspace()
    ox = 0
    for sh in sheets:
        def P(p): return (p[0] + ox, p[1])
        for it in sh.items:
            k, L = it[0], it[1]
            if k == "line": msp.add_line(P(it[2]), P(it[3]), dxfattribs={"layer": L})
            elif k == "poly":
                pts, closed, fill, alpha = it[2], it[3], it[4], it[5]
                if fill and L.endswith("PATT") or (fill and L in ("A-WALL", "A-SECT")):
                    h = msp.add_hatch(color=LAYERS[L][0] if L in LAYERS else 7, dxfattribs={"layer": L})
                    h.paths.add_polyline_path([P(p) for p in pts], is_closed=True)
                    if L in ("A-WALL", "A-SECT"): msp.add_lwpolyline([P(p) for p in pts], close=True, dxfattribs={"layer": L})
                else:
                    msp.add_lwpolyline([P(p) for p in pts], close=closed, dxfattribs={"layer": L})
                    if fill and L not in ("A-WMRK",) and alpha >= 0.99 and len(pts) <= 8:
                        h = msp.add_hatch(color=LAYERS.get(L, (7,))[0], dxfattribs={"layer": L})
                        h.paths.add_polyline_path([P(p) for p in pts], is_closed=True)
            elif k == "text":
                x, y, s, h, al, rot = it[2], it[3], it[4], it[5], it[6], it[7]
                amap = {"BL": TextEntityAlignment.BOTTOM_LEFT, "BC": TextEntityAlignment.BOTTOM_CENTER, "MC": TextEntityAlignment.MIDDLE_CENTER,
                        "ML": TextEntityAlignment.MIDDLE_LEFT, "BR": TextEntityAlignment.BOTTOM_RIGHT, "MR": TextEntityAlignment.MIDDLE_RIGHT,
                        "TL": TextEntityAlignment.TOP_LEFT, "TC": TextEntityAlignment.TOP_CENTER}
                for j, ln in enumerate(str(s).split("\n")):
                    t = msp.add_text(ln, height=h, rotation=rot, dxfattribs={"layer": L})
                    t.set_placement(P((x, y - j * h * 1.5)), align=amap.get(al, TextEntityAlignment.BOTTOM_LEFT))
            elif k == "circle":
                msp.add_circle(P(it[2]), it[3], dxfattribs={"layer": L})
            elif k == "arc":
                msp.add_arc(P(it[2]), it[3], it[4], it[5], dxfattribs={"layer": L})
            elif k == "dim":
                a, b, off, txt = it[2], it[3], it[4], it[5]
                ang = math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))
                nx, ny = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
                base = (a[0] + nx * off + ox, a[1] + ny * off)
                d = msp.add_linear_dim(base=base, p1=P(a), p2=P(b), angle=ang, dimstyle="EZDXF",
                                       override={"dimtxt": sh.ph(2.2), "dimasz": sh.ph(1.2), "dimexe": sh.ph(1), "dimexo": sh.ph(1),
                                                 "dimtsz": sh.ph(0.9), "dimdec": 0, "dimgap": sh.ph(0.6)},
                                       text=txt if txt else "<>", dxfattribs={"layer": L})
                d.render()
        ox += sh.W + gap
    doc.saveas(path)
    return path


# ====================================================================== PDF backend
def _pdf_sheet(sh, fig):
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, sh.W); ax.set_ylim(0, sh.H); ax.set_aspect("equal"); ax.axis("off")
    pt_per_model = 72 / 25.4 / sh.scale   # model mm -> points on paper
    ha = {"L": "left", "C": "center", "R": "right"}; va = {"B": "bottom", "M": "center", "T": "top"}
    for it in sh.items:
        k, L = it[0], it[1]
        col, lw, ls = LAYERS.get(L, (7, 18, "#2B2824", 0.3, "CONTINUOUS"))[2], LAYERS.get(L, (0, 0, 0, 0.3))[3], LAYERS.get(L, (0, 0, 0, 0, "CONTINUOUS"))[4]
        lsty = {"DASHED": (0, (5, 3)), "DASHDOT": (0, (8, 3, 1.5, 3))}.get(ls, "solid")
        z = 1 if L.endswith("PATT") else 3
        if k == "line":
            ax.plot([it[2][0], it[3][0]], [it[2][1], it[3][1]], color=col, lw=lw, ls=lsty, solid_capstyle="butt", zorder=z)
        elif k == "poly":
            pts, closed, fill, alpha = it[2], it[3], it[4], it[5]
            if fill:
                ax.add_patch(MPoly(pts, closed=True, fc=fill, ec=col if lw else "none", lw=lw, alpha=alpha, ls=lsty, zorder=z))
            else:
                ax.add_patch(MPoly(pts, closed=closed, fill=False, ec=col, lw=lw, ls=lsty, zorder=z))
        elif k == "text":
            x, y, s, h, al, rot, bold, c2 = it[2:10]
            fs = h * pt_per_model / 0.72
            kw = dict(fontsize=fs, rotation=rot, ha=ha[al[1]], va=va[al[0]], color=c2 or col, family=FONT,
                      fontweight="semibold" if bold else "normal", zorder=6, linespacing=1.35, rotation_mode="anchor")
            if L == "A-WMRK": kw.update(alpha=0.13, fontweight="semibold")
            ax.text(x, y, s, **kw)
        elif k == "circle":
            ax.add_patch(Circle(it[2], it[3], fill=bool(it[4]), fc=it[4] or "none", ec=col, lw=lw, zorder=z))
        elif k == "arc":
            c, r, a0, a1 = it[2:6]
            ax.add_patch(Arc(c, 2 * r, 2 * r, theta1=a0, theta2=a1, ec=col, lw=lw, zorder=z))
        elif k == "dim":
            a, b, off, txt = it[2:6]
            ang = math.atan2(b[1] - a[1], b[0] - a[0]); nx, ny = -math.sin(ang), math.cos(ang)
            A = (a[0] + nx * off, a[1] + ny * off); B = (b[0] + nx * off, b[1] + ny * off)
            ext = sh.ph(1)
            for p, q in ((a, A), (b, B)):
                sgn = 1 if off > 0 else -1
                ax.plot([p[0] + nx * sgn * ext, q[0] + nx * sgn * ext], [p[1] + ny * sgn * ext, q[1] + ny * sgn * ext], color=col, lw=0.2, zorder=z)
            ax.plot([A[0], B[0]], [A[1], B[1]], color=col, lw=0.25, zorder=z)
            t = sh.ph(0.9)
            for q in (A, B):
                ax.plot([q[0] - t * math.cos(ang + math.pi / 4), q[0] + t * math.cos(ang + math.pi / 4)],
                        [q[1] - t * math.sin(ang + math.pi / 4), q[1] + t * math.sin(ang + math.pi / 4)], color=col, lw=0.6, zorder=z)
            L_ = math.dist(a, b)
            s = txt or f"{L_:.0f}"
            g = sh.ph(0.8)
            deg = math.degrees(ang)
            if deg > 90.1 or deg < -89.9: deg += 180
            ax.text((A[0] + B[0]) / 2 + nx * g, (A[1] + B[1]) / 2 + ny * g, s, fontsize=sh.ph(2.1) * pt_per_model / 0.72,
                    rotation=deg, ha="center", va="bottom" if off > 0 or True else "top", family=FONT, color=col, zorder=6, rotation_mode="anchor")


def to_pdf(sheets, path, cover=None):
    with PdfPages(path) as pdf:
        if cover: cover(pdf)
        for sh in sheets:
            fig = plt.figure(figsize=(sh.paper[0] / 25.4, sh.paper[1] / 25.4))
            fig.patch.set_facecolor("white")
            _pdf_sheet(sh, fig)
            pdf.savefig(fig); plt.close(fig)
        d = pdf.infodict(); d["Title"] = sheets[0].code.split("-")[0] if sheets else ""; d["Author"] = BRAND; d["Creator"] = BRAND
    return path


def sheet_png(sh, path, dpi=60):
    fig = plt.figure(figsize=(sh.paper[0] / 25.4, sh.paper[1] / 25.4))
    fig.patch.set_facecolor("white"); _pdf_sheet(sh, fig)
    fig.savefig(path, dpi=dpi); plt.close(fig)
    return path
