"""Step 1 of the night run: find the newest copy of each report and put it in input/.
READ-ONLY on the mailbox: it saves attachments to disk. Nothing is sent, moved, deleted or marked as read.

  demo mode     the "mailbox" is sample_inbox/<date>/ (invented files, works on any computer)
  folder mode   the reports land in one folder (config "drop_folder"); the newest file whose name has the word wins.
                Works with any mail program on any computer.
  outlook mode  the classic desktop Outlook on Windows (pip install pywin32). Follows, step by step, a version that runs
                every night on a real laptop (Inbox and its folders, company senders, newest copy). THIS file
                itself has not been run on Windows yet: do the test that only looks first (--dry-run).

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

def _sender_address(mail):
    """Inside a company the sender often has no plain email address in Outlook (type 'EX'): ask for the real one."""
    try:
        if mail.SenderEmailType == "EX":
            user = mail.Sender.GetExchangeUser()
            if user is not None: return (user.PrimarySmtpAddress or "").lower()
        return (mail.SenderEmailAddress or "").lower()
    except Exception:
        return ""

def newest_outlook(day):
    import win32com.client                                             # Windows only
    import subprocess, time
    try: was_open = "OUTLOOK.EXE" in subprocess.run(["tasklist", "/FI", "IMAGENAME eq OUTLOOK.EXE", "/NH"], capture_output=True, text=True, timeout=30).stdout.upper()
    except Exception: was_open = True
    ns = win32com.client.Dispatch("Outlook.Application").GetNamespace("MAPI")   # starts Outlook if it is closed
    if not was_open: time.sleep(90)                                    # just started: give the mailbox time to receive
    since = day - dt.timedelta(days=CFG["look_back_days"])
    restrict = f"[ReceivedTime] >= '{since:%m/%d/%Y} 12:00 AM'"
    stage = Path(tempfile.mkdtemp()); best = {}; ending = CFG.get("trusted_sender_ending", "").lower()
    skip = {"deleted items", "junk email", "drafts", "sent items", "outbox"}

    def walk(folder):                                                  # the Inbox and every folder inside it
        if folder.Name.lower() in skip: return
        try:
            for mail in folder.Items.Restrict(restrict):
                try:
                    if mail.Class != 43 or mail.Attachments.Count == 0: continue      # 43 = a normal email
                    t = mail.ReceivedTime; received = dt.datetime(t.year, t.month, t.day, t.hour, t.minute, t.second)
                    for i in range(1, mail.Attachments.Count + 1):
                        att = mail.Attachments.Item(i); fname = (att.FileName or "").lower()
                        for name, word in CFG["reports"].items():
                            if word.lower() in fname and fname.endswith((".xlsx", ".xls", ".csv")) and (name not in best or received > best[name][1]):
                                if ending and not _sender_address(mail).endswith(ending): continue
                                best[name] = (att, received)
                except Exception:
                    continue                                           # one odd item never stops the run
        except Exception:
            pass
        for sub in folder.Folders: walk(sub)

    walk(ns.GetDefaultFolder(6))                                       # 6 = Inbox
    found = {}
    for name, (att, received) in best.items():
        att.SaveAsFile(str(stage / name))                              # the only thing done to the mailbox: a read
        if (stage / name).stat().st_size > 0: found[name] = (stage / name, received)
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
            try: open(dest, "a").close()
            except OSError: raise PermissionError(f"{name} is open in Excel: close it and run again")
            old = ARCHIVE / dt.date.fromtimestamp(dest.stat().st_mtime).isoformat(); old.mkdir(parents=True, exist_ok=True)
            shutil.move(str(dest), old / name)
        shutil.copy(src, dest); os.utime(dest, (received.timestamp(), received.timestamp()))   # file date = when the email arrived
    return result

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    day = dt.date.fromisoformat(args[0]) if args else (dt.date(2026, 11, 18) if CFG["mode"] == "demo" else dt.date.today())
    print(json.dumps(fetch(day, dry="--dry-run" in sys.argv), indent=1))
