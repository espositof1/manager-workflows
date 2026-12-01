"""Step 2 of the night run: builds the daily report and the recap page from the three files in input/
(SoVi demo, invented data).   .venv/bin/python build_recap.py [YYYY-MM-DD]
Out: output/Daily_report_<date>.xlsx · output/recap_<date>.html · output/recap_<date>.json
The column "My forecast" is typed by hand in the report. It is never overwritten: every new report carries it
over from the one before, and a report rebuilt on the same day is backed up to output/_backup/ first.
This script only checks that the pieces are there. Whether the numbers make sense is the morning review's job."""
import calendar, collections, datetime as dt, json, shutil, sys
from pathlib import Path
from openpyxl import Workbook, load_workbook

HERE = Path(__file__).parent
DAY = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.date(2026, 11, 18)
YEST = DAY - dt.timedelta(days=1)
DAYS = calendar.monthrange(DAY.year, DAY.month)[1]

def rows(path):
    ws = load_workbook(path, read_only=True).active
    it = ws.iter_rows(values_only=True); head = next(it)
    return [dict(zip(head, r)) for r in it]

need = ["Retail_yesterday.xlsx", "Stock_and_orders.xlsx", "Final_deliveries.xlsx"]
missing = [n for n in need if not (HERE / "input" / n).exists()]
if missing: sys.exit("MISSING INPUT: " + ", ".join(missing))

deliv = rows(HERE / "input" / "Final_deliveries.xlsx")
retail = rows(HERE / "input" / "Retail_yesterday.xlsx")
stock = rows(HERE / "input" / "Stock_and_orders.xlsx")
targets = rows(HERE / "targets.xlsx")

mtd = collections.Counter(); yday = collections.Counter(); tgt = collections.Counter(); aged = collections.Counter()
for r in deliv: mtd[r["Area"]] += r["Units"]
for r in retail: yday[r["Area"]] += r["Units"]
for r in targets: tgt[r["Area"]] += r["Monthly target"]
for r in stock: aged[r["Area"]] += r["Older than 90 days"]

# what was typed by hand in the newest earlier report
out = HERE / "output"; out.mkdir(exist_ok=True)
mine = {}; today_file = out / f"Daily_report_{DAY}.xlsx"
earlier = sorted(p for p in out.glob("Daily_report_*.xlsx") if p.stem[-10:] <= DAY.isoformat())
if earlier:
    for r in rows(earlier[-1]): mine[r["Area"]] = r.get("My forecast")
if today_file.exists():
    (out / "_backup").mkdir(exist_ok=True); shutil.copy(today_file, out / "_backup" / f"{today_file.stem}_{dt.datetime.now():%H%M%S_%f}.xlsx")
retail_dates = sorted({r["Date"] for r in retail})

areas = []
for a in sorted(tgt):
    forecast = round(mtd[a] / YEST.day * DAYS)                      # same pace until month end
    areas.append({"area": a, "yesterday": yday[a], "sold": mtd[a], "target": tgt[a], "forecast": forecast,
                  "my_forecast": mine.get(a),
                  "status": "on track" if forecast >= tgt[a] else "behind", "old_stock": aged[a]})
total = {k: sum(x[k] for x in areas) for k in ("yesterday", "sold", "target", "forecast", "old_stock")}

# the checks the page calls "checked"
checks = {
    "three reports in": not missing,
    "every store has a target": {r["Store"] for r in deliv} <= {r["Store"] for r in targets},
}

wb = Workbook(); ws = wb.active; ws.title = "Daily report"
ws.append(["Area", "Yesterday", "Sold (month to date)", "Target", "Forecast", "Status", "Units older than 90 days", "My forecast"])
for x in areas: ws.append([x["area"], x["yesterday"], x["sold"], x["target"], x["forecast"], x["status"], x["old_stock"], x["my_forecast"]])
ws.append(["Total", total["yesterday"], total["sold"], total["target"], total["forecast"], "", total["old_stock"], None])
target = out / f"Daily_report_{DAY}.xlsx"
if target.exists():
    try: open(target, "a").close()
    except OSError: sys.exit(f"{target.name} is open in Excel: close it and run again")
wb.save(target)

data = {"date": DAY.isoformat(), "retail_file_is_for": retail_dates[-1] if retail_dates else None, "areas": areas, "total": total, "checks": checks, "behind": [x["area"] for x in areas if x["status"] == "behind"]}
json.dump(data, open(out / f"recap_{DAY}.json", "w", encoding="utf-8"), indent=1)

tr = "".join(f'<tr><td>{x["area"]}</td><td>{x["yesterday"]}</td><td>{x["sold"]}</td><td>{x["target"]}</td><td>{x["forecast"]}</td>'
             f'<td class="{"ok" if x["status"] == "on track" else "late"}">{x["status"]}</td></tr>' for x in areas)
ck = "".join(f'<li>{"✓" if v else "✗"} {k}</li>' for k, v in checks.items())
html = f"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Daily recap {DAY}</title>
<style>body{{font:16px -apple-system,'Segoe UI',Arial,sans-serif;background:#FAF8F5;color:#1C1A17;margin:0;padding:20px;max-width:560px}}
h1{{font-size:22px;margin:0 0 4px}}.s{{color:#6E695F;font-size:13px;margin:0 0 14px}}
.k{{display:flex;gap:10px;margin:0 0 14px}}.k div{{flex:1;background:#fff;border:1px solid #E4E0D8;border-radius:10px;padding:10px}}
.k b{{display:block;font-size:24px}}.k span{{font-size:12px;color:#6E695F}}
table{{width:100%;border-collapse:collapse;font-size:14.5px;font-variant-numeric:tabular-nums;background:#fff;border:1px solid #E4E0D8}}
th{{font-size:11px;text-transform:uppercase;color:#6E695F;text-align:right;padding:7px}}td{{text-align:right;padding:8px 7px;border-top:1px solid #E4E0D8}}
th:first-child,td:first-child{{text-align:left}}.ok{{color:#1F7A4A;font-weight:700}}.late{{color:#B4540A;font-weight:700}}
ul{{list-style:none;padding:0;font-size:14px;color:#1F7A4A}}.n{{font-size:12px;color:#6E695F}}</style>
<h1>Daily recap</h1><p class="s">{DAY:%A %d %B} · built overnight from 3 reports · sales of {data["retail_file_is_for"]}</p>
<div class="k"><div><b>{total["yesterday"]}</b><span>sold yesterday</span></div><div><b>{total["sold"]} / {total["target"]}</b><span>month to date / target</span></div><div><b>{total["forecast"]}</b><span>forecast at this pace</span></div></div>
<table><tr><th>Area</th><th>Yest.</th><th>Sold</th><th>Target</th><th>Forecast</th><th>Status</th></tr>{tr}</table>
<p><b>Needs attention:</b> {", ".join(data["behind"]) or "nothing"} · {total["old_stock"]} units older than 90 days.</p>
<ul>{ck}</ul><p class="n">SoVi is an invented company. None of these numbers are real.</p>"""
open(out / f"recap_{DAY}.html", "w", encoding="utf-8").write(html)
print(json.dumps(data, indent=1)); sys.exit(0 if all(checks.values()) else 1)
