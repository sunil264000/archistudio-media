"""Build content/tracker.xlsx from content/tracker.csv (the CSV is the source of truth).
Usage: python3 tools/tracker.py
"""
import csv, os
from collections import Counter
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = f"{ROOT}/content/tracker.csv", f"{ROOT}/content/tracker.xlsx"
rows = list(csv.DictReader(open(SRC, encoding="utf-8")))

INK, GOLD = "1B2430", "E8B04A"
STATUS_FILL = {"posted": "C8E6C9", "scheduled": "D6EAF8", "rendered": "FFF3C4", "audio_ready": "FCE4D6",
               "scripted": "EFE3F7", "idea": "F2F2F2", "blocked": "F8C9C4"}
SERIES_FILL = {"Chandigarh Decoded": "E3F2FD", "Archi Quiz": "FFF8E1", "Architecture Explained": "E8F5E9"}
thin = Side(style="thin", color="D0D4DA")
B = Border(left=thin, right=thin, top=thin, bottom=thin)
HEAD = Font(name="Arial", bold=True, color="FFFFFF", size=10)
BODY = Font(name="Arial", size=10)

wb = Workbook()
ws = wb.active; ws.title = "Content"
cols = list(rows[0].keys())
widths = dict(id=9, series=22, ep=5, title=38, topic_notes=40, status=13, voiced=8, post_date_ist=17, scheduler=20,
              video_url=40, sources=40, notes=44)
ws.append([c.replace("_", " ").title() for c in cols])
for c in range(1, len(cols) + 1):
    cell = ws.cell(row=1, column=c); cell.font = HEAD; cell.fill = PatternFill("solid", fgColor=INK)
    cell.alignment = Alignment(vertical="center", horizontal="center", wrap_text=True); cell.border = B
ws.row_dimensions[1].height = 24
for r in rows:
    vals = []
    for c in cols:
        v = r[c]
        if c == "ep" and v.lstrip("-").isdigit(): v = int(v)
        vals.append(v)
    ws.append(vals)
    i = ws.max_row
    for c, name in enumerate(cols, 1):
        cell = ws.cell(row=i, column=c); cell.font = BODY; cell.border = B
        cell.alignment = Alignment(vertical="top", wrap_text=name in ("title", "topic_notes", "notes", "sources"))
    st = ws.cell(row=i, column=cols.index("status") + 1)
    st.fill = PatternFill("solid", fgColor=STATUS_FILL.get(r["status"], "FFFFFF")); st.alignment = Alignment(horizontal="center", vertical="top")
    se = ws.cell(row=i, column=cols.index("series") + 1)
    se.fill = PatternFill("solid", fgColor=SERIES_FILL.get(r["series"], "FFFFFF"))
    u = ws.cell(row=i, column=cols.index("video_url") + 1)
    if r["video_url"].startswith("http"): u.hyperlink = r["video_url"]; u.font = Font(name="Arial", size=10, color="1F5FBF", underline="single")
for c, name in enumerate(cols, 1): ws.column_dimensions[get_column_letter(c)].width = widths.get(name, 14)
ws.freeze_panes = "C2"; ws.auto_filter.ref = ws.dimensions
dv = DataValidation(type="list", formula1='"' + ",".join(STATUS_FILL) + '"', allow_blank=True)
ws.add_data_validation(dv); dv.add(f"{get_column_letter(cols.index('status') + 1)}2:{get_column_letter(cols.index('status') + 1)}2000")

# Summary sheet with live formulas
sm = wb.create_sheet("Summary")
sm["A1"] = "ArchiStudio content pipeline"; sm["A1"].font = Font(name="Arial", bold=True, size=14, color=INK)
sm["A2"] = "Counts update automatically from the Content sheet."; sm["A2"].font = Font(name="Arial", italic=True, size=9, color="6B7280")
series = ["Chandigarh Decoded", "Archi Quiz", "Architecture Explained", "Channel trailer"]
statuses = list(STATUS_FILL)
sm.append([])
sm.append(["Series"] + [s.replace("_", " ").title() for s in statuses] + ["Total"])
hr = sm.max_row
for c in range(1, len(statuses) + 3):
    cell = sm.cell(row=hr, column=c); cell.font = HEAD; cell.fill = PatternFill("solid", fgColor=INK); cell.border = B
    cell.alignment = Alignment(horizontal="center")
scol = get_column_letter(cols.index("series") + 1); tcol = get_column_letter(cols.index("status") + 1)
for s in series:
    r = sm.max_row + 1
    sm.cell(row=r, column=1, value=s).font = Font(name="Arial", bold=True, size=10)
    for j, st in enumerate(statuses, 2):
        sm.cell(row=r, column=j, value=f'=COUNTIFS(Content!${scol}:${scol},$A{r},Content!${tcol}:${tcol},"{st}")')
    last = get_column_letter(len(statuses) + 1)
    sm.cell(row=r, column=len(statuses) + 2, value=f"=SUM(B{r}:{last}{r})")
    for c in range(1, len(statuses) + 3): sm.cell(row=r, column=c).border = B
r = sm.max_row + 1
sm.cell(row=r, column=1, value="Total").font = Font(name="Arial", bold=True, size=10)
for c in range(2, len(statuses) + 3):
    L = get_column_letter(c); sm.cell(row=r, column=c, value=f"=SUM({L}{hr + 1}:{L}{r - 1})").font = Font(name="Arial", bold=True, size=10)
    sm.cell(row=r, column=c).border = B
sm.column_dimensions["A"].width = 26
for c in range(2, len(statuses) + 3): sm.column_dimensions[get_column_letter(c)].width = 13

lim = wb.create_sheet("Limits")
lim.append(["Service", "Free-plan limit", "How the autopilot handles it"])
for c in range(1, 4):
    cell = lim.cell(row=1, column=c); cell.font = HEAD; cell.fill = PatternFill("solid", fgColor=INK)
for row in [
    ("Metricool", "20 scheduled posts / month (IG+YT on one post)", "Used first each month, then Buffer"),
    ("Buffer", "10 scheduled posts per channel at a time", "Tops up daily as posts go out"),
    ("ElevenLabs", "Free monthly character credits", "Voiced reels only while credits last; quizzes need no voice"),
    ("GitHub repo", "~5 GB soft limit", "Old videos can be removed from v/ after they are posted"),
]: lim.append(list(row))
for c, w in zip("ABC", (16, 44, 56)): lim.column_dimensions[c].width = w
for rr in lim.iter_rows(min_row=2):
    for cell in rr: cell.font = BODY; cell.alignment = Alignment(wrap_text=True, vertical="top")

wb.save(OUT)
print(OUT, len(rows), dict(Counter(r["status"] for r in rows)))
