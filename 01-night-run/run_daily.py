"""The night run: get the newest reports (fetch_reports.py) -> if one is new, build the report and the recap.
  .venv/bin/python run_daily.py [YYYY-MM-DD] [--force]
Safe to repeat: nothing new in the mailbox = nothing rebuilt. That is why it can run twice (evening and morning):
the second run is the safety net for the first.
Writes output/last_run.json and adds a line to output/run_log.jsonl. The morning review reads both."""
import datetime as dt, json, subprocess, sys
from pathlib import Path
from fetch_reports import CFG, fetch

HERE = Path(__file__).parent; OUT = HERE / "output"; OUT.mkdir(exist_ok=True)
if sys.stdout is not None and hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # Windows consoles
args = [a for a in sys.argv[1:] if not a.startswith("--")]
DAY = dt.date.fromisoformat(args[0]) if args else (dt.date(2026, 11, 18) if CFG["mode"] == "demo" else dt.date.today())
log = {"day": DAY.isoformat(), "started": dt.datetime.now().isoformat(timespec="seconds"), "steps": {}}
status = "ok"
try:
    got = fetch(DAY); log["reports"] = got
    missing = [n for n, r in got.items() if r["status"] == "missing"]; new = [n for n, r in got.items() if r["status"] == "new"]
    log["steps"]["fetch"] = f"{len(new)} new, {len(got) - len(new) - len(missing)} unchanged" + (f", missing: {', '.join(missing)}" if missing else "")
    if missing: status = "missing reports"
    elif not new and "--force" not in sys.argv and (OUT / f"Daily_report_{DAY}.xlsx").exists(): log["steps"]["build"] = "nothing new, not rebuilt"
    else:
        r = subprocess.run([sys.executable, str(HERE / "build_recap.py"), DAY.isoformat()], capture_output=True, text=True)
        log["steps"]["build"] = "report and recap built" if r.returncode == 0 else (r.stderr.strip()[-300:] or "a check failed")
        if r.returncode != 0: status = "build failed"
except Exception as e:
    status = f"error: {e}"
log["status"] = status; log["finished"] = dt.datetime.now().isoformat(timespec="seconds")
json.dump(log, open(OUT / "last_run.json", "w"), indent=1)
open(OUT / "run_log.jsonl", "a").write(json.dumps(log) + "\n")
if sys.stdout is not None: print(json.dumps(log, indent=1))
sys.exit(0 if status == "ok" else 1)
