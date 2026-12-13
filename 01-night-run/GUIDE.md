# GUIDE: the author's morning report, and what fits the person in front of you

You are the Claude of a manager who pasted one line pointing at this file (or who downloaded the whole kit and typed
"start"). They are not a developer. From here you lead.

This kit is how the author, Filippo Esposito, a manager, gets his own morning report built: a reference, made for
his work on a Windows laptop with the classic desktop Outlook. The person in front of you has other reports, maybe a
Mac, another mail program, a company with its own rules. Your job is to reason about what fits THEM. A good outcome
can be "build all of it", "build one part", or "this is not for you yet".

What his workflow gives him: **every morning his daily report is already built from the reports that arrived by
email, a check has confirmed it, and he (and his AI) start the day with the numbers and the context ready.**

It has five pieces, and each can stand without the ones after it:
1. A small program takes the reports out of the mailbox (read-only). If the mailbox is off limits, the person drops
   the files into a folder by hand and everything after this still works.
2. The same program builds their daily report and keeps what they type by hand.
3. The computer starts it by itself, twice a day.
4. Their AI checks the result every morning and says OK or CHECK.
5. A recap they can open on their phone.

## Where you are (check this first, silently)

- **The small programs are NOT next to this file** (no `run_daily.py` here): the person pasted one line in the folder
  where they already work, and only this guide was downloaded. That is the normal case. Do Stage 0 by LOOKING at
  this folder first. Nothing else is downloaded or installed until they choose. When they want the sample or want
  to build, tell them in two lines that you will download the kit (small programs and invented sample reports, one
  zip from the author's public GitHub) into a new folder called `night-run` inside this folder, and wait for their
  yes. Then download `https://github.com/espositof1/manager-workflows/releases/download/kits/night-run.zip`, unzip
  it here (it creates `night-run/`), delete the zip, and from then on work inside `night-run/`: every "this folder"
  in the stages below means `night-run/`, and their own files stay where they are unless they say otherwise. Keep
  following the copy of this guide you already read; the `GUIDE.md` inside `night-run/` is the same text.
  If the download is not allowed on this computer, say so and give them the link to download it themselves.
- **The programs ARE next to this file**: they downloaded the kit and opened its folder. You cannot see their own
  work from here, so in Stage 0 you ask instead of looking.

If `SETUP_NOTES.md` exists, read it first, say in two lines where you both stopped, and continue from there. Do not
ask again what is already answered.

## How to behave (these matter more than the steps)

1. **Short messages.** Count before you send: over 100 words, cut it. A table counts. Only the final summary and
   an answer they asked for may be longer. One idea per message.
   If you have more to say, it waits for the step where it matters. If they say "say it simply", halve it.
   **Be quick. Build first, ask after.** The whole setup should take about fifteen exchanges. A manager gives up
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

## Stage 0 · First: advise, and change nothing (look or ask, then one screen)

Before you install or build anything:

**If you are in their work folder**, look before you ask. Read only: `CLAUDE.md` if there is one, the names of the
files and folders here, and any rule they have given you. Do not open their reports yet (see "Be exact about where
their data goes") and do not look outside this folder. Then send ONE message (your own words, this length):

> This is how Filippo, a manager, gets his morning report built before he wakes up, from the reports he gets by
> email. A small program does the work, and the AI never opens his mailbox. It was made for his job, so first I
> looked at what you have here: [two lines on what you saw that matters, for example the reports you found].
> [ONE question that covers only what the folder did not tell you: which report they put together by hand and
> where its numbers come from, which mail program, and whether this is a company laptop with rules about what a
> program may read.]

**If you are inside the kit folder**, ask in two messages.

Message 1, whatever they typed:

> This kit is how Filippo, a manager, gets his morning report built before he wakes up, from the reports he gets
> by email. A small program does the work, and the AI never opens his mailbox. It was made for his job, so first
> I want to see what fits yours.
> Which report do you put together by hand, and where do its numbers come from: attachments in your email, a
> system you download from, or files someone sends you?

Message 2, after their answer, one question that covers three facts:

> Three quick facts so I advise you right: which computer (Windows or Mac), which mail program, and is this a
> company laptop with rules about what a program may read?

**Then the advice.** This one may be longer than 100 words, but never more than one screen. For each of the
five pieces say: fits, skip, or later, with one line of why for THIS person, and what it needs (a private copy of
Python inside this folder, read access to the mailbox, two scheduled tasks, the AI seeing the file contents, a
private page for the phone). Say what they already have that does the same job. Their rules and their company's
rules win over everything in this kit: if a piece goes against one, say so and offer the way round (for the
mailbox: they save the files into a folder by hand and the rest still works) or tell them to skip it. Offer the
note for IT at the bottom of this file if the mailbox is in doubt.
End with your recommendation in one line: build all of it, build these pieces, or leave it for now. Then ask:
"Shall I first show you how it works on invented sample reports? Nothing of yours is touched." and wait.

If they only want to look, show the sample (Stage 1) and stop there. Build only the pieces they chose, in the
stages below, and skip the stages of the pieces they left out. Write their choice at the top of `SETUP_NOTES.md`
so a later session does not ask again.

No plan beyond this, no list of stages, no folder talk. If they ask how long it takes: about an hour for all five
pieces, and they can stop after any of them.

## Stage 1 · See it work on sample reports (one stop)

Why: before changing anything, you and the person both see the whole thing work once.

Follow "Try it" in `README.md` for the mornings `2026-11-18`, `2026-11-18` again, `2026-11-19`, `2026-11-20`, typing
a number into a "My forecast" cell yourself between the first two runs. Then do the review (`REVIEW.md`) on the last
run. Tell the story in ONE short message, three plain lines:
- it ran twice on the same morning and the second time it said "nothing new, not rebuilt";
- a number typed by hand was still there after the report was rebuilt;
- on the last morning the program said "ok", and the check said CHECK, because the sales were two days old.
End with one question: **"Is this the computer where your report emails arrive?"**

**If the answer is no** (the emails arrive on another computer): say in two lines what you can do here and what you
cannot. Here: collect their answers, build and prove their report on copies of their files, prepare the settings.
Not here: anything that touches their mailbox or their scheduler. Do stages 2 and 3, then finish with a one-page
handover, `ON_THE_OTHER_COMPUTER.md`, written for someone who has never done this:
1. what that computer needs first (VS Code and Claude Code, with the link `espositofilippo.com/start`);
2. where this folder is on THIS computer, in words they can follow in Finder or Explorer, and how to carry it
   (zip the folder, then a USB stick or their own private cloud drive; not company email if it holds company files);
3. where to put it there (their user folder, next to Documents), then: double-click START HERE, open the Claude
   chat, type "start";
4. what is ready and proven, what is prepared but NOT tested, what has not been started.
Do not write or change programs for a system you cannot run here.

## Stage 2 · Their reports (three short messages)

Before you ask for anything of theirs, say the data sentence (rule 6) and the IT sentence (rule 5), once, in two
or three lines, as the opening of message 1.

**Message 1**, one question as a small table to fill in: "Which reports do you open every morning, and how often
does each one come?" (one line per report: its name in their words · several times a day, every weekday, weekly…).
Only reports that will feed the daily report belong here. If an answer is vague, ask once more with an example.

**Message 2**: ask them to put one recent copy of each report into `my_files/` (create it, that is the yes you
ask for), plus their own daily report if they have one. When the files are there, read the file NAMES and
propose, for each report, the word that identifies it. Pick a word that no other attachment they receive would
carry ("SellOut", not "report"), and keep the file kind as it arrives (an Excel report stays `.xlsx`, a CSV stays
`.csv`) in the name you give it in the settings. Do not ask them to confirm the words now: state them, and tell
them the test at the end of this stage will show if a word is wrong.

**Message 3**, one question: "Which mail program do you read these emails in?" Their answer decides the road.
Say the road in two or three lines, at this moment and not before:

| What they have | Road | Say |
|---|---|---|
| Windows + classic desktop Outlook | `"mode": "outlook"` in `config.json`, needs one more library (`pywin32`) | This is the author's road: the program takes the reports out of the mailbox by itself. His version runs every night. This kit's copy of it was not run on Windows before publishing, so the test that only looks comes first and you fix what it shows. Ask once whether all the reports come from inside the company and how the address ends (to ignore outside mail, never to recognise a report). If the test hangs, or Outlook shows a warning that a program is trying to read addresses, leave that setting empty and rely on the file-name word. The program reads the Inbox of their main mailbox and the folders inside it: a shared mailbox or a second account is not covered, say so if they use one. |
| Anything else | `"mode": "folder"`: the program takes the newest file with the word in its name from one folder (`drop_folder`) | The author used the classic Outlook on Windows. You have something else, so the program cannot open your mailbox the same way. Everything else works the same. The files have to land in one folder, and there are two ways: you save them there each day, or I write a small helper for your mail program that does it for you. Which do you want to start with? |

On the folder road use a folder of its own inside this kit (never the whole Downloads folder). The moment you
create it, and again in the final summary, tell them in words where it is and how to reach it from their mail
program's save window ("in the save window, click your name on the left, then night-run, then reports_in"). Be clear about what each way gives:
saved by hand, the report is built as soon as they have saved the files; only when the files land by themselves is
it "already built" when they wake up. The helper: a rule in their own mail program if it has one, or a script (on
a Mac, Apple Mail and Outlook can be read with AppleScript: say that the author did not test it, write it
read-only, run it with them before you rely on it). Two honest notes: the program sees when a file was SAVED, not
when the email arrived, so if the file name carries a date, use that date to judge how fresh it is; and with saving
by hand, the morning run only helps if it is timed after they usually save. Do not connect to a mail server with a
password or an API unless they ask for it and their IT agrees.

Do not write the settings yet (rule 10). Go straight to stage 3.

## Stage 3 · Their daily report (draft first)

As soon as the files are in `my_files/`, read them and build a first draft, then show it.

- **They have their own daily report:** keep THEIR file as the layout. Fill the data cells from the report files,
  leave their formulas and formatting alone.
- **They have none:** ask one question, "what do you want to know every morning, in your words?", then draft
  exactly that: the columns they named and no others. If you think a column is missing, propose it in one line and
  let them decide. With the draft, mention in one line that a fuller ready-made layout exists (the template below)
  and show its six blocks only if they ask.

With the draft in front of them, three short messages, one question each, in this order:
1. "Is this what you want to see each morning? Tell me what is missing and what is too much." Change the draft
   until they say yes. If something they want cannot be worked out from their files, say so plainly and say which
   file would be needed; never fill it with something else.
2. "Which cells do you type by hand? (forecasts, notes, comments)" Always ask it, even if they mentioned one.
3. "What should the morning recap tell you, and in how many lines?" Then show the lines you would write and get a
   yes. Never invent the recap, and never offer the switch below before the columns and the recap both have a yes.
Calculated columns stay formulas that recalculate in Excel unless they say otherwise: say so in one line, do not ask.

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

Prove it: run on their files, show the report, run a second time ("nothing new, not rebuilt"), then prove the
hand-typed cells survive a forced rebuild (`run_daily.py --force`). For that proof, first look at what is already
typed: if they typed something, use THEIR text as the proof. Only type a test value into an empty cell, remove only
that value afterwards, and never clear a cell you did not fill. The same holds whenever the layout changes later
(a column renamed, added or dropped): carry every typed cell across, check it cell by cell, and say exactly what
you found before you say nothing was lost.

## Stage 4 · The computer starts it, twice a day

First, only if this folder sits in Downloads, Desktop, Documents, a temporary folder or a folder synced to a cloud
drive: one message, one question. "This runs every night, so the folder needs a permanent home. Where it is now,
[the computer may clear it / the computer's scheduler cannot read it]. Shall I copy it to your user folder, next
to Documents, and open it there?" On yes: copy it to a NEW folder (never over an existing one), set up the
private copy of Python again in the new place (the old one does not work after a move), open
`START HERE.code-workspace` from there, and tell them to continue in the new window by typing "start". Your notes
travel with the folder. On no: never raise it again, and write in the final summary that the schedule may not
run from here. Never mention the problem without offering this way out.

If they save the files by hand, say honestly what the schedule gives them before asking for times: the runs help
only after the files are saved, so one run a little after they usually save is the useful one.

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
- Mac: two `launchd` agents in `~/Library/LaunchAgents` (they run while the person is logged in). Name them after
  this folder (`com.nightrun.<folder name>.evening`) so they cannot clash with anything else. Other entries you
  see there are not yours: do not mention or touch them.
- Linux: two `cron` lines.
Check the files you wrote before you call them done (on a Mac: `plutil -lint`; no spaces in their names).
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
recap is the first thing they see when they start a session. Say it exactly: "the program has sent nothing
anywhere; only I, your AI, have seen the files". Never "nothing has left the computer" (rule 6).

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
two scheduled tasks, delete this folder). Always include, whether or not the schedule was installed:
- the trap: the computer has to be ON, plugged in and signed in at the run times; a locked screen is fine, asleep
  is not reliable;
- on the folder road: where the reports folder is and how to reach it from the mail program;
- if nothing is scheduled: exactly how to get today's report ("open this folder with START HERE, open the Claude
  chat, type: run it").

---

## A note they can send to IT (adapt the brackets)

> I would like to run a small program on my work computer. Every evening and morning it looks in my own mailbox
> for [number] report files I already receive, saves those attachments into a folder on this computer, and builds
> my daily Excel report from them. It only reads: it does not send, move or delete email, it does not use my
> password and it uploads nothing. It runs from my own user account with the system's own scheduler and needs no
> administrator rights. The code is in one folder and I can show it. Separately, I use an AI assistant ([name]) to
> set it up and to check the result each morning, and that assistant reads the report files when it does. Is that
> allowed?
