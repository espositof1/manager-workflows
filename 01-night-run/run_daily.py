"""The night run: get the newest reports (fetch_reports.py) -> if one is new, build the report and the recap.
  .venv/bin/python run_daily.py [YYYY-MM-DD] [--force]
Safe to repeat: nothing new in the mailbox = nothing rebuilt. That is why it can run twice (evening and morning):
the second run is the safety net for the first.
Writes output/last_run.json and adds a line to output/run_log.jsonl. The morning review reads both."""
import datetime as dt, json, os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent; OUT = HERE / "output"; OUT.mkdir(exist_ok=True)
if sys.stdout is not None and hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")   # Windows consoles
args = [a for a in sys.argv[1:] if not a.startswith("--")]
log = {"day": None, "started": dt.datetime.now().isoformat(timespec="seconds"), "steps": {}}
status = "ok"
try:                                                   # everything is inside the try: even a broken setup leaves a line in the log
    from fetch_reports import CFG, SCAN, fetch
    DAY = dt.date.fromisoformat(args[0]) if args else (dt.date(2026, 11, 18) if CFG["mode"] == "demo" else dt.date.today())
    log["day"] = DAY.isoformat()
    last = json.load(open(OUT / "last_run.json", encoding="utf-8")) if (OUT / "last_run.json").exists() else {}
    got = fetch(DAY); log["reports"] = got; log["scan"] = dict(SCAN)
    count = lambda st: [n for n, r in got.items() if r["status"] == st]
    missing, new, kept = count("missing"), count("new"), count("kept")
    log["steps"]["fetch"] = f"{len(new)} new, {len(count('unchanged'))} unchanged" + (f", not found this time, older copy used: {', '.join(kept)}" if kept else "") + (f", missing: {', '.join(missing)}" if missing else "")
    retry = last.get("day") == DAY.isoformat() and last.get("status") == "build failed"       # the last try failed: try again
    if missing: status = "missing reports"             # never had this file: nothing to build from
    elif not new and not retry and "--force" not in sys.argv and (OUT / f"Daily_report_{DAY}.xlsx").exists(): log["steps"]["build"] = "nothing new, not rebuilt"
    else:
        r = subprocess.run([sys.executable, str(HERE / "build_recap.py"), DAY.isoformat()], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env={**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8"})
        log["steps"]["build"] = "report and recap built" if r.returncode == 0 else ((r.stderr or "").strip()[-300:] or "a check failed")
        if r.returncode != 0: status = "build failed"
except Exception as e:
    status = f"error: {e}"
log["status"] = status; log["finished"] = dt.datetime.now().isoformat(timespec="seconds")
json.dump(log, open(OUT / "last_run.json", "w", encoding="utf-8"), indent=1)
open(OUT / "run_log.jsonl", "a", encoding="utf-8").write(json.dumps(log) + "\n")
if sys.stdout is not None: print(json.dumps(log, indent=1))
sys.exit(0 if status == "ok" else 1)
