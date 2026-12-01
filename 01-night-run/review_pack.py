"""The fact sheet for the morning review. It counts again with its own code and puts the new report next to the
one before. It judges nothing: Claude reads this page (see REVIEW.md) and says OK or CHECK.
  .venv/bin/python review_pack.py                       print the page
  .venv/bin/python review_pack.py --close OK "one line" record the verdict (OK or CHECK) for the last run
  .venv/bin/python review_pack.py --status              one line: is a review due?"""
import collections, datetime as dt, json, sys
from pathlib import Path
from openpyxl import load_workbook

HERE = Path(__file__).parent; OUT, INPUT = HERE / "output", HERE / "input"
STATE = OUT / "review_state.json"
run = json.load(open(OUT / "last_run.json", encoding="utf-8")) if (OUT / "last_run.json").exists() else None
state = json.load(open(STATE, encoding="utf-8")) if STATE.exists() else {}
def review_key():
    """A run that rebuilt nothing has nothing new to review: the verdict of the last run that built stays valid."""
    if not run: return None
    runs = [json.loads(l) for l in open(OUT / "run_log.jsonl", encoding="utf-8").read().splitlines()] if (OUT / "run_log.jsonl").exists() else [run]
    built = [r for r in runs if r.get("steps", {}).get("build") != "nothing new, not rebuilt"]
    return (built[-1] if built else run)["started"]

def table(path):
    it = load_workbook(path, read_only=True).active.iter_rows(values_only=True); head = next(it)
    return [dict(zip(head, r)) for r in it]

if "--status" in sys.argv:
    if not run: sys.exit("NOT OK: the night run never happened")
    v = state.get(review_key())
    print(f"Run of {run['day']} ({run['status']}): " + (f"reviewed, {v['verdict']}: {v['summary']}" if v else "REVIEW DUE")); sys.exit(0)
if "--close" in sys.argv:
    i = sys.argv.index("--close"); verdict, summary = sys.argv[i + 1].upper(), sys.argv[i + 2]
    assert verdict in ("OK", "CHECK"), "verdict must be OK or CHECK"
    state[review_key()] = {"verdict": verdict, "summary": summary, "closed": dt.datetime.now().isoformat(timespec="minutes")}
    json.dump(state, open(STATE, "w", encoding="utf-8"), indent=1); print("recorded:", verdict, "-", summary); sys.exit(0)

if not run: sys.exit("No run to review: output/last_run.json is missing.")
day = dt.date.fromisoformat(run["day"]); yest = (day - dt.timedelta(days=1)).isoformat()
print(f"FACT SHEET for the run of {run['day']}  (<> marks two numbers that differ)\n")
print("1. THE RUNS")
for line in open(OUT / "run_log.jsonl", encoding="utf-8").read().splitlines()[-4:]:
    r = json.loads(line); print(f"   {r['started']}  day {r['day']}  status: {r['status']}  {r['steps']}")

print("\n2. THE INPUT FILES")
deliv, retail = table(INPUT / "Final_deliveries.xlsx"), table(INPUT / "Retail_yesterday.xlsx")
for name in sorted(p.name for p in INPUT.glob("*.xls*")):
    got = dt.date.fromtimestamp((INPUT / name).stat().st_mtime); age = (day - got).days
    print(f"   {name:24} arrived {got}  ({age} day(s) before the run day){'  <>' if age else ''}  this run: {run.get('reports', {}).get(name, {}).get('status', '?')}")
rd = sorted({r["Date"] for r in retail}); dd = max(r["Date"] for r in deliv)
print(f"   sales dates inside the retail file: {', '.join(rd) or 'none'}   expected: {yest}{'' if rd == [yest] else '  <>'}")
print(f"   last sale date inside the deliveries file: {dd}   expected: {yest}{'' if dd == yest else '  <>'}")

print("\n3. COUNTED AGAIN FROM THE INPUT FILES, NEXT TO THE REPORT")
mtd = collections.Counter(); yd = collections.Counter()
for r in deliv: mtd[r["Area"]] += r["Units"]
for r in retail: yd[r["Area"]] += r["Units"]
reports = sorted(OUT.glob("Daily_report_*.xlsx")); new = table(reports[-1]) if reports else []
old = table(reports[-2]) if len(reports) > 1 else []
rep = {r["Area"]: r for r in new}
print(f"   report file: {reports[-1].name if reports else 'NONE'}{'' if reports and reports[-1].stem.endswith(run['day']) else '  <> not the run day'}")
for a in sorted(mtd):
    r = rep.get(a, {}); s, y = r.get("Sold (month to date)"), r.get("Yesterday")
    print(f"   {a}: sold recount {mtd[a]} / report {s}{'' if s == mtd[a] else '  <>'}   yesterday recount {yd[a]} / report {y}{'' if y == yd[a] else '  <>'}")
t = rep.get("Total", {}); print(f"   Total: sold recount {sum(mtd.values())} / report {t.get('Sold (month to date)')}{'' if t.get('Sold (month to date)') == sum(mtd.values()) else '  <>'}")
same = sum(r["Units"] for r in deliv if r["Date"] in rd)
print(f"   units in the retail file: {sum(yd.values())}   units on the same dates in the deliveries file: {same}{'' if same == sum(yd.values()) else '  <>'}")

print("\n4. THE NEW REPORT NEXT TO THE ONE BEFORE")
if not old: print("   no earlier report to compare with")
else:
    print(f"   {reports[-2].name} -> {reports[-1].name}"); prev = {r["Area"]: r for r in old}
    for a, r in rep.items():
        for col, v in r.items():
            if col != "Area" and prev.get(a, {}).get(col) != v: print(f"   {a} · {col}: {prev.get(a, {}).get(col)} -> {v}")
    for a in sorted(set(prev) - set(rep)): print(f"   {a}: in the old report, not in the new one  <>")

print("\n5. THE RECAP")
rec = OUT / f"recap_{run['day']}.json"
if rec.exists():
    j = json.load(open(rec, encoding="utf-8")); tt = j["total"]
    print(f"   {tt['sold']} sold of {tt['target']}, forecast {tt['forecast']}, behind: {', '.join(j['behind']) or 'nobody'}{'' if tt['sold'] == sum(mtd.values()) else '  <>'}")
else: print("   no recap for the run day  <>")
print("\nTo record the verdict:  review_pack.py --close OK|CHECK \"one line\"")
