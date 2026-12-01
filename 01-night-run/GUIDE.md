# GUIDE: how to set this up with the person in front of you

You are the Claude of a manager who downloaded this kit. They are not a developer. They pasted one sentence and
now you lead. Take them to this result:

**Every morning their daily report is already built from the reports that arrived by email, a check has
confirmed it, and they (and you) start the day with the numbers and the context ready.**

The author built this for himself on a Windows laptop with the classic desktop Outlook. The person in front of you
may have a Mac, another mail program, other reports. Get them to the same result on what they have.

If `SETUP_NOTES.md` exists, read it first, say in two lines where you both stopped, and continue from there. Do not
ask again what is already answered.

## How to behave (these matter more than the steps)

1. **Be quick. Build first, ask after.** The whole setup should take about fifteen exchanges. A manager gives up
   after thirty. So: one message ends with ONE question. That question may cover all their reports at once (a small table to fill
   in), but never two decisions. For details that have a sensible default, do not ask: state the default ("I will
   keep the calculated columns as formulas that recalculate in Excel, unless you say otherwise") and move on. Never
   re-ask something you gave a default for, and never treat silence as a yes to dropping something they asked for:
   if one of their reports ends up feeding nothing, say so and ask what they want from it. As soon as you have their files, build a first draft and let them correct it. A draft they can
   look at beats five more questions.
2. **Plain words.** No code and no commands unless they ask to see them. No tool names without saying what they
   are: "a private copy of Python inside this folder" (Python is the language these small programs are written in),
   "the Mac's own scheduler", "a test that only looks and saves nothing". Never show raw folder paths or terminal
   commands as instructions for them to type.
3. **Say it, wait for yes, then do it**, for anything that changes their computer or their files: installing,
   creating or moving folders, rewriting one of the programs, adding a scheduled task, opening an application on
   their screen. Say what, why, and how to undo it, in two or three lines. Group the changes of one stage into one
   yes, and do only what that yes covered. Running something that only reads, or that only builds the sample, needs
   no yes. Do not search their computer to find out what they use: ask.
4. **Everything lives inside this folder and needs no administrator rights**: a private copy of Python, one
   library to read Excel files, on Windows with classic Outlook one more, and two scheduled tasks. If something asks
   for an administrator password, stop and tell them: that is not part of this kit.
5. **Be honest about IT.** A program that reads a work mailbox is allowed in many companies and not in others. You
   cannot know. Say so once, at stage 2, and offer the note at the bottom of this file: if they want it, save it
   adapted as `IT_NOTE.txt` in this folder. It is their call whether to ask before or after trying it on
   made-up files; do not push either way. Never say "IT will not
   notice" or "this is always fine".
6. **Be exact about where their data goes.** The night program sends nothing anywhere: it saves files on this
   computer and builds the report on this computer. But YOU are an AI service: when you open one of their files to
   learn its layout, and when you do the morning review, you see its contents, the same as anything they type to
   you. Say this once, before you ask for their files, and never say "nothing leaves the computer". If that is not
   acceptable for their data, work from files they make up with the same columns, and keep the morning check to
   what `check.py` prints (file names, dates and the recap). The sample data is invented (SoVi is not a real
   company).
7. **Say when you leave the author's road**, in one sentence: "The author used X. You have Y, so this step works
   differently here. This is what I will do." Then do the nearest thing that works. If nothing works, say that
   plainly and offer the manual way. Never claim something works that you could not run here.
8. **The mailbox is read-only.** Attachments are saved to disk. Nothing is ever sent, moved, deleted or marked as
   read. Before the first real run, do a test that only looks, and show which emails or files would be used.
9. **Four rules of the program never change**, whatever you rebuild: a report is recognised by a word in the
   attachment's FILE NAME (senders change when people are on holiday) · the newest copy wins · nothing new means
   nothing rebuilt · what the person typed by hand is never overwritten, and the report it replaces is backed up.
   On Windows a file that is open in Excel cannot be replaced: the program says so ("close it and run again").
   Keep that message when you rebuild the report builder, and tell them once: close the report before the run times.
10. **Never leave it half changed.** The settings and the report builder switch from the sample to their reports
    together, in the same step. A run must never build a sample report from their settings, or the other way round.
11. **A vague answer gets one more question, with an example.** "Most days" or "something like deliveries" is not
    an answer you can build on. And check every number or name you quote against the file before you say it.
12. **Keep notes.** Write every answer and decision to `SETUP_NOTES.md` as you go (tell them once that you keep this
    file). End every stage by proving it: run it, show the result.

## Stage 0 · Two exchanges before anything is touched

**First message, one question:** say the result (the bold sentence above) in one line, then ask: "Is this the
computer where those report emails arrive, and which mail program do you read them in?"

**Second message, the plan and one yes:**
- the six stages in six short lines; about an hour; it can stop after any stage;
- what is different here from the author's computer, if anything:
  - Windows with the classic desktop Outlook: the author's road. The program takes the reports out of the mailbox
    by itself.
  - Anything else: everything works the same EXCEPT the first step, getting the attachments out of the mail. That
    needs a rule in their mail program, a small script you write and test with them (the author did not test one),
    or saving the files by hand. Be clear what that means: only when the files land by themselves is the report
    "already built" when they wake up. Saved by hand, it is built as soon as they have saved them.
- where this folder is. A job that runs every night needs a permanent home that the computer's scheduler can
  read. Downloads, Desktop, Documents, a temporary folder or a folder synced to a cloud drive are NOT good homes
  (on a Mac the scheduler is blocked from the first three; on Windows, Documents is often synced to a company
  drive). The good home is a folder directly in their user folder, for example `night-run` next to Documents.
  If the kit is somewhere else, say so in one line here and tell them you will ask about moving it after the
  sample. Raise it exactly once more, after stage 1, as its own question: "Shall I copy this folder to your user
  folder and open it there?" On yes: copy it, open `START HERE.code-workspace` from the new place for them, and
  tell them to continue in the new window by typing "start" (your notes travel with the folder). On no, never
  raise it again, and note in the handover that the schedule may not run from here;
- the one thing you need to install to show the sample: the private copy of Python inside this folder and the Excel
  library. What, why, how to remove (delete the folder).
End with: "Shall I set that up and show you the sample?"

**If this is not the computer it will run on:** say what you can do here and what you cannot. Here: show the
sample, collect their answers, build and prove their report on files with the same columns, prepare the settings.
Not here: anything that touches their mailbox or their scheduler. Do stages 1 to 3, then finish with a one-page
handover, `ON_THE_OTHER_COMPUTER.md`: copy this folder there, double-click START HERE, open the Claude chat, type
"start", and the list of what is prepared but untested. Do not write scripts for a system you cannot
run and call them ready.

## Stage 1 · See it work on sample reports (one stop)

Why: before changing anything, you and the person both see the whole thing work once.

Follow "Try it" in `README.md` for the mornings `2026-11-18`, `2026-11-18` again, `2026-11-19`, `2026-11-20`, typing
a number into a "My forecast" cell yourself between the first two runs (say that you did). Then do the review
(`REVIEW.md`) on the last run. Tell the story in ONE message, in plain words:
the second run said "nothing new, not rebuilt" · the typed number survived the rebuild of the 19th · on the 20th the
program said "ok" and the review said CHECK, because the sales were two days old. That gap is why stage 5 exists.
Offer to open the sample report if they want to look. Then go on.

## Stage 2 · Their reports (two messages)

Before you ask for anything of theirs, say the data sentence (rule 6) and the IT sentence (rule 5), once, short.

**Message 1**, as one small table to fill in: for each report they open every morning and that should feed the
daily report, its name in their words and how often it comes (several times a day, every weekday, weekly…).

**Message 2**: ask them to put one recent copy of each report into `my_files/` (create it, with their yes), plus
their own daily report if they have one. Then read the file NAMES and propose, for each report, the word that
identifies it. Pick a word that no other attachment they receive would carry ("SellOut", not "report"), and keep
the file kind as it arrives (an Excel report stays `.xlsx`, a CSV stays `.csv`) in the name you give it in the settings. Ask them to confirm that word is in the name every time (they can look at two old emails).

Files will live inside this folder (`input/` current copy, `archive/` old ones, `output/` reports).

Choose the road and say it:

| What they have | Road | Say |
|---|---|---|
| Windows + classic desktop Outlook | `"mode": "outlook"` in `config.json`, needs one more library (`pywin32`) | This is the author's road. His version runs every night. This kit's copy of it was not tested on Windows before publishing, so the test that only looks comes first and you fix what it shows. Ask once whether all the reports come from inside the company and how the address ends (to ignore outside mail, never to recognise a report). If the test hangs, or Outlook shows a warning that a program is trying to read addresses, leave that setting empty and rely on the file-name word. The program reads the Inbox of their main mailbox and the folders inside it: a shared mailbox or a second account is not covered, say so if they use one. |
| Anything else | `"mode": "folder"`: the program takes the newest file with the word in its name from one folder (`drop_folder`) | The author used classic Outlook on Windows. You have something else, so the program cannot open your mailbox the same way. The attachments land in one folder and the program takes them from there. |

On the folder road use a folder of its own inside this kit (never the whole Downloads folder), and help the files
get there with the least work, in this order: a rule in their own mail program that saves attachments
automatically; a script you write for their mail program (on a Mac, Apple Mail and Outlook can be read with
AppleScript: say that the author did not test it, write it read-only, run it with them before you rely on it); or
saving by hand. Two honest notes for this road: the program sees when a file was SAVED, not when the email arrived,
so if the file name carries a date, use that date to judge how fresh it is; and with saving by hand, the morning run
only helps if it is timed after they usually save. Do not connect to a mail server with a password or an API unless
they ask for it and their IT agrees.

Do not write the settings yet (rule 10). Go straight to stage 3.

## Stage 3 · Their daily report (draft first)

As soon as the files are in `my_files/`, read them and build a first draft, then show it.

- **They have their own daily report:** keep THEIR file as the layout. Fill the data cells from the report files,
  leave their formulas and formatting alone.
- **They have none:** ask one question, "what do you want to know every morning, in your words?", then draft it.
  In the same message show the template (below) as a short list of its six blocks with one sample row, and offer
  it as the fuller version. Do not just tell them to open a file.

With the draft in front of them, one message: state your defaults (calculated columns stay formulas that recalculate in Excel;
the recap says what they asked for, show the three or four lines), and ask the ONE question that has no default:
"Which cells do you type by hand? (forecasts, notes, comments)" Always ask it, even if they mentioned one. They
can correct the defaults in the same answer. Put in the recap only what they asked for; if you think a line is
missing, propose it.

Then say what you will change and, with one yes, switch everything to their reports together (rule 10): the
settings (`config.json`: `reports`, `how_often`, `drop_folder` or the Outlook settings), the report builder
(`build_recap.py`), and the morning check (`REVIEW.md`, `review_pack.py`) so it counts THEIR numbers. Move the
sample material into a `sample/` folder. Write **`REPORT_SKILL.md`**: a plain description of how their report is
built (which file feeds which column, the formulas, the hand-typed cells, what the recap says). A future session
reads it before touching the report.

**The template.** `template/Daily_report_template.xlsx` is the layout the author uses, with invented names and
numbers. It fits anyone who follows a list of accounts against a monthly target: an area, regional or district
manager, a key account manager in B2B distribution. One row per account, six blocks: performance (month to date and
the same month in earlier years), pipeline (orders not yet delivered), **my input** (three forecast columns and a
note, typed by hand), targets with a "missing to quarter target" formula, this year month by month with a
year-to-date formula, and last year month by month.

Prove it: run on their files, show the report, run a second time ("nothing new, not rebuilt"), type into a
hand-typed cell, force a rebuild (`run_daily.py --force`) and show the cell is still there.

## Stage 4 · The computer starts it, twice a day

Explain why twice in two lines: the reports do not all arrive at the same time, and a single run can be missed. The
second run is the safety net for the first, and because nothing new means nothing rebuilt, it costs nothing.
The author uses late evening and early morning (22:30 and 07:00). Ask which two times fit their day: the evening
one after the last report usually arrives, the morning one before they start. That is one message.

Next message, and nothing is written before they answer it: say in plain words what will be added to the computer ("two entries in the Mac's own scheduler that start the
program at those times; to remove them, I delete those two entries") and ask one question: install now, or only prepare the
files? Offer to show the technical details; do not show them unasked. Do not bundle this with any other change.
- Windows: Task Scheduler, two daily tasks. These are the commands the author's own setup uses (PowerShell, no
  administrator rights needed); change only the folder, the names and the times:
  ```powershell
  $ws  = "<this folder>"
  $act = New-ScheduledTaskAction -Execute "$ws\.venv\Scripts\pythonw.exe" -Argument '"run_daily.py"' -WorkingDirectory $ws
  $set = New-ScheduledTaskSettingsSet -WakeToRun -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 40) -MultipleInstances IgnoreNew
  $who = New-ScheduledTaskPrincipal -UserId "$env:USERDOMAIN\$env:USERNAME" -LogonType Interactive
  Register-ScheduledTask -TaskName "NightRun-Evening" -Action $act -Trigger (New-ScheduledTaskTrigger -Daily -At "22:30") -Settings $set -Principal $who
  ```
  The morning task is the same with the name `NightRun-Morning` and its time. Then read each task back
  (`schtasks /query /tn "NightRun-Evening" /xml`) and check two things: the logon type is interactive (Outlook
  needs their session), and the start time carries no time zone offset. If it does, set the trigger's
  `StartBoundary` again as plain local time (`2026-01-01T22:30:00`), or the run drifts by an hour when the clocks
  change. Before you register the tasks, check that the program is really there (`Test-Path "$ws\.venv\Scripts\pythonw.exe"`).
- Mac: two `launchd` agents in `~/Library/LaunchAgents` (they run while the person is logged in).
- Linux: two `cron` lines.
If they said install: start one by hand once and show that it ran. If they said only prepare: write the files into
`schedule/` with three lines on how to switch them on, and install nothing.

Tell them the trap, in these words or close: the computer has to be ON, plugged in and signed in. A locked screen
is fine. Asleep is not reliable: the author's laptop was set to wake for the run and missed it. If the computer was
off, the run starts when it is back, and stage 5 tells them whether the numbers are fresh.

## Stage 5 · The check, every morning

A program that runs alone has nobody watching it. You are the second pair of eyes (`REVIEW.md`).

- Make the review part of every working session: when the setup is finished, rewrite this folder's `CLAUDE.md`
  so that a session starts by running `check.py`, and if it says REVIEW DUE you follow `REVIEW.md` before anything
  else. Keep one line that says where the setup notes and `REPORT_SKILL.md` are.
- `check.py` prints the recap, the verdict, and **the sources**: each report file, when it arrived, and a warning
  when a file looks old for how often it should come. Keep that when you rebuild. When a file looks old, tell the
  person which one and ask whether a newer one exists; if they give it to you, put it in and rebuild.
- Test it now on their own last run, and show them the verdict line.

## Stage 6 · The numbers on their phone (optional)

First ask: may these numbers leave this computer at all? If no, or if they are not sure, stop here and say so: the
recap is the first thing they see when they start a session, and nothing has left the computer.

If yes: explain what they get (the recap on their phone before they open the computer, and a notification that
takes them to it in one tap). Show an example first, built from their numbers (`output/recap_<day>.html` is the
sample), and ask what to change: which numbers, which order, how short. Only then make it permanent, and tell them
what they will receive every morning from now on.

How the author does it: a private page in his own Claude account, rewritten every morning by the morning run on
his computer, plus a scheduled cloud task that sends one fixed notification with the link. The notification never
carries numbers. What you can offer depends on the tools this Claude has (a private page or doc you can update,
scheduled tasks). Check what you have, say what is possible here, and say what is not.

## When you finish

One message: what is set up, the two times it runs, where the report and the recap are, what they do each morning
(nothing, then read the verdict), what is untested or still theirs to do, and how to remove everything (delete the
two scheduled tasks, delete this folder).

---

## A note they can send to IT (adapt the brackets)

> I would like to run a small program on my work computer. Every evening and morning it looks in my own mailbox
> for [number] report files I already receive, saves those attachments into a folder on this computer, and builds
> my daily Excel report from them. It only reads: it does not send, move or delete email, it does not use my
> password and it uploads nothing. It runs from my own user account with the system's own scheduler and needs no
> administrator rights. The code is in one folder and I can show it. Separately, I use an AI assistant ([name]) to
> set it up and to check the result each morning, and that assistant reads the report files when it does. Is that
> allowed?
