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
import datetime as dt, filecmp, json, os, shutil, sys
from pathlib import Path

HERE = Path(__file__).parent
CFG = json.load(open(HERE / "config.json", encoding="utf-8-sig"))
SCAN = {}          # what the last look at the mailbox saw (folders, emails, errors): goes into the run log
INPUT, ARCHIVE, BOX = HERE / "input", HERE / "archive", HERE / "sample_inbox"

def newest_demo(day, dry=False):
    found = {}
    for folder in sorted((p for p in BOX.iterdir() if p.is_dir() and p.name <= day.isoformat()), reverse=True):
        for name in CFG["reports"]:
            if name not in found and (folder / name).exists():
                found[name] = (folder / name, dt.datetime.fromisoformat(folder.name + "T06:00:00"), name)
    return found

def _fits(name, word, fname):
    """The word is in the file name AND the file is the kind the report is configured as (.xlsx, .csv...)."""
    return word.lower() in fname.lower() and fname.lower().endswith(Path(name).suffix.lower())

def _valid(name, path):
    """A real file of the right kind? An Excel file starts with the letters PK. A broken download does not."""
    if path.stat().st_size == 0: return False
    return path.read_bytes()[:2] == b"PK" if Path(name).suffix.lower() in (".xlsx", ".xlsm") else True

def newest_folder(day, dry=False):
    box = Path(CFG["drop_folder"]).expanduser(); box = box if box.is_absolute() else HERE / box; found = {}
    for name, word in CFG["reports"].items():
        hits = [p for p in box.iterdir() if p.is_file() and not p.name.startswith("~$") and _fits(name, word, p.name)
                and dt.date.fromtimestamp(p.stat().st_mtime) <= day]
        if hits:
            p = max(hits, key=lambda p: p.stat().st_mtime); found[name] = (p, dt.datetime.fromtimestamp(p.stat().st_mtime), p.name)
    SCAN.update(folder=str(box), files=len(list(box.iterdir())))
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

def newest_outlook(day, dry=False):
    import subprocess, time, win32com.client                           # Windows only
    try: was_open = "OUTLOOK.EXE" in subprocess.run(["tasklist", "/FI", "IMAGENAME eq OUTLOOK.EXE", "/NH"], capture_output=True, text=True, timeout=30).stdout.upper()
    except Exception: was_open = True
    ns = win32com.client.Dispatch("Outlook.Application").GetNamespace("MAPI")   # starts Outlook if it is closed
    if not was_open: time.sleep(90)                                    # just started: give the mailbox time to receive
    since = dt.datetime.combine(day - dt.timedelta(days=CFG["look_back_days"]), dt.time())
    stage = HERE / "_staging"; shutil.rmtree(stage, ignore_errors=True); best = {}; ending = CFG.get("trusted_sender_ending", "").lower()
    skip = {"deleted items", "junk email", "drafts", "sent items", "outbox"}
    SCAN.update(outlook_was_open=was_open, folders=0, emails_with_attachments=0, errors=[])

    def walk(folder):                                                  # the Inbox and every folder inside it
        if folder.Name.lower() in skip: return
        SCAN["folders"] += 1
        try:
            items = folder.Items; items.Sort("[ReceivedTime]", True)   # newest first; dates are compared here, in
            for mail in items:                                         # Python, so the computer's date format never matters
                try:
                    if mail.Class != 43: continue                      # 43 = a normal email
                    t = mail.ReceivedTime; received = dt.datetime(t.year, t.month, t.day, t.hour, t.minute, t.second)
                    if received < since: break
                    if mail.Attachments.Count == 0: continue
                    SCAN["emails_with_attachments"] += 1
                    for i in range(1, mail.Attachments.Count + 1):
                        att = mail.Attachments.Item(i); fname = att.FileName or ""
                        for name, word in CFG["reports"].items():
                            if _fits(name, word, fname) and (name not in best or received > best[name][1]):
                                if ending and not _sender_address(mail).endswith(ending): continue
                                best[name] = (att, received, fname)
                except Exception:
                    continue                                           # one odd item never stops the run
        except Exception as e:
            SCAN["errors"].append(f"{folder.Name}: {e}"[:200])
        for sub in folder.Folders: walk(sub)

    walk(ns.GetDefaultFolder(6))                                       # 6 = Inbox (of the main mailbox only)
    found = {}
    for name, (att, received, fname) in best.items():
        if dry: found[name] = (None, received, fname); continue        # a test that only looks saves nothing
        stage.mkdir(exist_ok=True); att.SaveAsFile(str(stage / name))  # the only thing done to the mailbox: a read
        found[name] = (stage / name, received, fname)
    return found

def fetch(day, dry=False):
    found = {"outlook": newest_outlook, "folder": newest_folder}.get(CFG["mode"], newest_demo)(day, dry)
    INPUT.mkdir(exist_ok=True); result = {}
    for name in CFG["reports"]:
        dest = INPUT / name
        have = {"received": dt.datetime.fromtimestamp(dest.stat().st_mtime).isoformat(timespec="minutes")} if dest.exists() else None
        if name not in found:                                          # not in the mailbox now: keep working with the copy we have
            result[name] = {"status": "kept", "note": "not found this time, the copy already here is used", **have} if have else {"status": "missing"}; continue
        src, received, original = found[name]
        if src is None:                                                # dry run on Outlook: nothing was saved
            result[name] = {"status": "would use", "file": original, "received": received.isoformat(timespec="minutes")}; continue
        if not _valid(name, src):
            result[name] = {"status": "kept", "note": f"{original} is not a readable file of the right kind, ignored", **have} if have else {"status": "missing", "note": f"{original} is not a readable file of the right kind"}; continue
        if dest.exists() and filecmp.cmp(src, dest, shallow=False):
            result[name] = {"status": "unchanged", **have}; continue
        result[name] = {"status": "new", "file": original, "received": received.isoformat(timespec="minutes")}
        if dry: continue
        if dest.exists():
            try: open(dest, "a").close()
            except OSError: raise PermissionError(f"{name} is open in Excel: close it and run again")
            old = ARCHIVE / dt.date.fromtimestamp(dest.stat().st_mtime).isoformat(); old.mkdir(parents=True, exist_ok=True)
            shutil.move(str(dest), old / name)
        shutil.copy(src, dest); os.utime(dest, (received.timestamp(), received.timestamp()))   # file date = when the email arrived
    shutil.rmtree(HERE / "_staging", ignore_errors=True)
    return result

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    day = dt.date.fromisoformat(args[0]) if args else (dt.date(2026, 11, 18) if CFG["mode"] == "demo" else dt.date.today())
    print(json.dumps(fetch(day, dry="--dry-run" in sys.argv), indent=1))
