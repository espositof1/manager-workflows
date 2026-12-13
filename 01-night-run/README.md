# The Night Run Kit

**How my morning report builds itself, as an example you can copy.**

Reports arrive by email. A small program takes them out of the mailbox at night and builds my daily report.
In the morning my AI checks the result and tells me OK or CHECK. The AI never opens my mailbox.

It was built for my work, and yours is different. So don't copy it blind: let your own AI read it and tell you what fits.

**How to use it.** Open Claude Code in the folder where you work and paste this one line:

```
Download https://raw.githubusercontent.com/espositof1/manager-workflows/main/01-night-run/GUIDE.md into this folder as NIGHT_RUN_GUIDE.md. Then read that file word for word and follow it.
```

Your Claude reads how my workflow works, looks at what you have, and tells you which parts fit you and which to skip.
It changes nothing until you choose. The small programs are downloaded only if you decide to build, and it asks first.

Prefer to have the whole kit on your computer first? [Download it with one click](https://github.com/espositof1/manager-workflows/releases/download/kits/night-run.zip), open the folder, open the Claude chat and type **start**.

What you get:
- **The guide your Claude follows** (`GUIDE.md`): it advises first, then sets up the parts you chose, one question at a time
- **Three sample mornings** on invented data, so you see it work before anything of yours is touched
- **A daily report layout** to start from if you don't have one (`template/`)
- **The morning check** (`REVIEW.md`): your AI counts again and says OK or CHECK in one line
- **A short note for your IT**, if you want to ask first

Safe to try: step 1 runs on invented data only. SoVi is not a real company and none of the numbers are real.

**Start here:** open `START HERE.pdf` (one page of pictures), or: double-click `START HERE.code-workspace`, open the
Claude chat and type **start**.
GUIDE.md is the script your Claude follows to set this up on your computer, with your reports. The rest of this
file is the reference.

Reports arrive by email. A small program takes them out of the mailbox at night, builds one daily report and a recap
page, and Claude checks the result in the morning. SoVi is an invented company; none of the numbers are real.

    make_inputs.py     writes three mornings of invented "email" into sample_inbox/<date>/
    fetch_reports.py   step 1: newest copy of each report -> input/ (read-only on the mailbox)
    build_recap.py     step 2: the daily report (Excel), the recap page, the numbers as json
    run_daily.py       the night run: step 1, then step 2 only if a report is new
    review_pack.py     the fact sheet for the morning review (counts again, compares, judges nothing)
    REVIEW.md          how Claude does the morning review and records OK or CHECK
    check.py           the line a session starts with: the recap + is the review done
    config.json        demo, folder or outlook mode, the word that identifies each attachment, how often it comes
    GUIDE.md           the setup, stage by stage, for the Claude of the person who downloaded this
    template/          a daily report layout to start from (invented data), made by make_template.py
    targets.xlsx       monthly target per store

## Try it (any computer, about five minutes)

    python -m venv .venv && .venv/bin/pip install openpyxl      (Windows: .venv\Scripts\pip)
    .venv/bin/python make_inputs.py
    .venv/bin/python run_daily.py 2026-11-18        three reports arrive -> report built
    (open output/Daily_report_2026-11-18.xlsx, type a number in "My forecast", save)
    .venv/bin/python run_daily.py 2026-11-18        again -> "nothing new, not rebuilt"
    .venv/bin/python run_daily.py 2026-11-19        two new reports -> rebuilt, your forecast is still there
    .venv/bin/python run_daily.py 2026-11-20        only the stock report arrived -> the run still says "ok"

Then open Claude Code in this folder and say: **Follow REVIEW.md in this folder and review the last night run.**
It answers CHECK: the report of the 20th repeats the sales of the 18th. The program could not know. The review did.

## Use it on real mail (Windows, classic desktop Outlook)

1. `.venv\Scripts\pip install pywin32`
2. In config.json set `"mode": "outlook"` and, for each report, a word that appears in its attachment name.
   `trusted_sender_ending` (for example `@yourcompany.com`) skips mail from anyone else.
3. Task Scheduler: two daily tasks, late evening and early morning. Program `.venv\Scripts\pythonw.exe`, argument
   `run_daily.py`, "Start in" = this folder. Run only when the user is logged on; start as soon as possible after a
   missed start.
4. The computer stays ON and plugged in, signed in to Windows (a locked screen is fine). Asleep is not reliable.

Status: the sample, folder mode and the guided setup are tested on a Mac (2026-12-01). Outlook mode follows, step by
step, a version that runs every night on a real Windows laptop, and its logic was run against a simulated mailbox,
but this file has NOT been run on Windows yet: the test that only looks comes first. It reads the Inbox of the
main mailbox and the folders inside it; a shared mailbox or a second account is not covered.
The new Outlook, Outlook for Mac and other mail programs cannot be driven this way: use `"mode": "folder"` and let
the attachments land in one folder (`drop_folder`). Folder mode is tested (2026-12-01).
Ask your IT before reading a work mailbox with a program, even a read-only one.
