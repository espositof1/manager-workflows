"""The line a session starts with: the recap, whether the morning review is done, and the sources.
  .venv/bin/python check.py"""
import datetime as dt, json, subprocess, sys
from pathlib import Path
HERE = Path(__file__).parent; run = HERE / "output" / "last_run.json"
if not run.exists(): sys.exit("NOT OK: the night run never happened")
log = json.load(open(run, encoding="utf-8")); rec = HERE / "output" / f"recap_{log['day']}.json"
if rec.exists():
    j = json.load(open(rec, encoding="utf-8")); t = j["total"]
    print(f"Recap {log['day']} (sales of {j['retail_file_is_for']}): {t['sold']} sold of {t['target']}, forecast {t['forecast']}. Behind: {', '.join(j['behind']) or 'nobody'}.")
print(subprocess.run([sys.executable, str(HERE / "review_pack.py"), "--status"], capture_output=True, text=True).stdout.strip())

# The sources: which file fed the report, when it arrived, and a warning when it looks old for how often it comes.
cfg = json.load(open(HERE / "config.json", encoding="utf-8-sig")); day = dt.date.fromisoformat(log["day"])
def working_days_between(a, b):                       # working days after a, up to and including b
    return sum(1 for i in range(1, (b - a).days + 1) if (a + dt.timedelta(days=i)).weekday() < 5)
age = (dt.datetime.now() - dt.datetime.fromisoformat(log.get("finished", log["started"]))).total_seconds() / 3600
if age > 20: print(f"STALE: the last run finished {age:.0f} hours ago. The numbers above are from then. Was the computer off or asleep?")
if log.get("status") != "ok": print(f"NOT OK: the last run ended with: {log.get('status')}")
print("Sources:")
for name in cfg["reports"]:
    p = HERE / "input" / name
    if not p.exists(): print(f"  {name}: MISSING"); continue
    got = dt.date.fromtimestamp(p.stat().st_mtime); often = cfg.get("how_often", {}).get(name, "weekday")
    old = (day - got).days > 7 if often == "weekly" else (day - got).days > 0 if often == "daily" else working_days_between(got, day) > 0
    print(f"  {name}: arrived {got:%a %d %b} (comes: {often})" + ("  <- LOOKS OLD for a run on " + f"{day:%a %d %b}. Is there a newer one?" if old else ""))
