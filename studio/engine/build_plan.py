"""Build one plan: python3 studio/engine/build_plan.py studio/plans/pp_30x40_E.py [/tmp/studio_out]"""
import sys, os, importlib.util
sys.path.insert(0, os.path.dirname(__file__))
from sheets import build
from draw import sheet_png
spec = importlib.util.spec_from_file_location("plan", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
out = sys.argv[2] if len(sys.argv) > 2 else "/tmp/studio_out"
b = m.make(); meta = m.meta(b)
still = os.path.join(out, f"{b.title}_still.png")
sheets, dxf, pdf, js = build(b, meta, out, still=still)
os.makedirs(f"{out}/png", exist_ok=True)
for sh in sheets: sheet_png(sh, f"{out}/png/{sh.code.split('/')[-1]}.png", dpi=int(os.environ.get("DPI", 60)))
print(dxf, pdf, js)
