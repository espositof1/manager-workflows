"""Step 1 of the night run: find the newest copy of each report and put it in input/.
READ-ONLY on the mailbox: it saves attachments to disk. Nothing is sent, moved, deleted or marked as read.

  demo mode     the "mailbox" is sample_inbox/<date>/ (invented files, works on any computer)
  folder mode   the reports land in one folder (config "drop_folder"); the newest file whose name has the word wins.
                Works with any mail program on any computer.
  outlook mode  the classic desktop Outlook on Windows (pip install pywin32). Written from a pattern that runs
                every night on a real laptop, but THIS file has not been tested on Windows yet.

Rules that make it reliable:
  - a report is recognised by a word in the ATTACHMENT NAME, not by the sender (senders change on holidays)
  - the newest copy wins
  - a file with the same content as the one already in input/ is not new: nothing is replaced, nothing rebuilt
  - the copy it replaces goes to archive/<date it arrived>/
Called by run_daily.py.   .venv/bin/python fetch_reports.py [YYYY-MM-DD] [--dry-run]"""
import datetime as dt, filecmp, json, os, shutil, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
CFG = json.load(open(HERE / "config.json"))
INPUT, ARCHIVE, BOX = HERE / "input", HERE / "archive", HERE / "sample_inbox"

def newest_demo(day):
    found = {}
    for folder in sorted((p for p in BOX.iterdir() if p.is_dir() and p.name <= day.isoformat()), reverse=True):
        for name in CFG["reports"]:
            if name not in found and (folder / name).exists():
                found[name] = (folder / name, dt.datetime.fromisoformat(folder.name + "T06:00:00"))
    return found

def newest_folder(day):
    box = Path(CFG["drop_folder"]).expanduser(); found = {}
    for name, word in CFG["reports"].items():
        hits = [p for p in box.iterdir() if p.is_file() and word.lower() in p.name.lower() and p.suffix.lower() in (".xlsx", ".xls")
                and dt.date.fromtimestamp(p.stat().st_mtime) <= day]
        if hits:
            p = max(hits, key=lambda p: p.stat().st_mtime); found[name] = (p, dt.datetime.fromtimestamp(p.stat().st_mtime))
    return found

def newest_outlook(day):
    import win32com.client                                             # Windows only
    ns = win32com.client.Dispatch("Outlook.Application").GetNamespace("MAPI")
    since = day - dt.timedelta(days=CFG["look_back_days"])
    items = ns.GetDefaultFolder(6).Items.Restrict(f"[ReceivedTime] >= '{since:%m/%d/%Y} 12:00 AM'")   # 6 = Inbox
    items.Sort("[ReceivedTime]", True)                                 # newest first
    stage = Path(tempfile.mkdtemp()); found = {}; ending = CFG.get("trusted_sender_ending", "").lower()
    for mail in items:
        t = getattr(mail, "ReceivedTime", None)
        if t is None: continue
        if ending and not str(getattr(mail, "SenderEmailAddress", "")).lower().endswith(ending): continue
        for att in mail.Attachments:
            for name, word in CFG["reports"].items():
                if name not in found and word.lower() in att.FileName.lower() and att.FileName.lower().endswith((".xlsx", ".xls")):
                    att.SaveAsFile(str(stage / name))                  # the only thing done to the mailbox: a read
                    found[name] = (stage / name, dt.datetime(t.year, t.month, t.day, t.hour, t.minute, t.second))
        if len(found) == len(CFG["reports"]): break
    return found

def fetch(day, dry=False):
    found = {"outlook": newest_outlook, "folder": newest_folder}.get(CFG["mode"], newest_demo)(day)
    INPUT.mkdir(exist_ok=True); result = {}
    for name in CFG["reports"]:
        if name not in found: result[name] = {"status": "missing"}; continue
        src, received = found[name]; dest = INPUT / name
        if dest.exists() and filecmp.cmp(src, dest, shallow=False):
            result[name] = {"status": "unchanged", "received": dt.datetime.fromtimestamp(dest.stat().st_mtime).isoformat(timespec="minutes")}; continue
        result[name] = {"status": "new", "received": received.isoformat(timespec="minutes")}
        if dry: continue
        if dest.exists():
            old = ARCHIVE / dt.date.fromtimestamp(dest.stat().st_mtime).isoformat(); old.mkdir(parents=True, exist_ok=True)
            shutil.move(str(dest), old / name)
        shutil.copy(src, dest); os.utime(dest, (received.timestamp(), received.timestamp()))   # file date = when the email arrived
    return result

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    day = dt.date.fromisoformat(args[0]) if args else (dt.date(2026, 11, 18) if CFG["mode"] == "demo" else dt.date.today())
    print(json.dumps(fetch(day, dry="--dry-run" in sys.argv), indent=1))
