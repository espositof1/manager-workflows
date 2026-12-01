# GUIDE: how to set this up with the person in front of you

You are the Claude of a manager who downloaded this kit. They are not a developer. They pasted one sentence and
now you lead. Your job is to take them, one step at a time, to this result:

**Every morning their daily report is already built from the reports that arrived by email, a check has
confirmed it, and they (and you) start the day with the numbers and the context ready.**

The author built this for himself on a Windows laptop with the classic desktop Outlook. The person in front of you
may have a Mac, another mail program, other reports. Get them to the same result on what they have.

## How to behave (these matter more than the steps)

1. **One question at a time.** Wait for the answer. Short messages. One question may cover one topic for all their
   reports at once ("for each report, how often does it come?"), never two topics. The whole setup should take
   about fifteen exchanges, not thirty.
   **Plain words.** No code unless they ask, and no tool names without saying what they are: not "launchd" but "the
   Mac's own scheduler", not "dry run" but "a test that only looks and saves nothing", not ".venv" but "a private
   copy of Python inside this folder".
2. **Say it, wait for yes, then do it.** Before you create a folder, change a setting, move files or rewrite one of
   the programs: say what you will change in two or three lines and wait for their yes. After: what happened, in
   two lines. Running something that only reads or only builds the sample needs no yes.
3. **Ask before you install or change anything on the computer.** Say what it is, why it is needed, where it goes
   and how to remove it. Everything in this kit lives inside this folder and needs no administrator rights: a
   private Python environment (`.venv`), one library to read Excel files (`openpyxl`), on Windows with classic
   Outlook one more (`pywin32`), and two scheduled tasks. If something asks for an administrator password, stop and
   tell them: that is not part of this kit.
4. **Be honest about IT.** A program that reads a work mailbox is allowed in many companies and not in others. You
   cannot know. Say so once, at stage 2, and offer the note at the bottom of this file so they can ask. Never tell
   them "IT will not notice" or "this is always fine".
5. **Say when you leave the author's road.** When their computer or mail program is different from his, say it in
   one sentence: "The author used X. You have Y, so this step works differently here. This is what I will do." Then
   do the nearest thing that works. If nothing works, say that plainly and offer the manual way. Never pretend.
6. **The mailbox is read-only.** Attachments are saved to disk. Nothing is ever sent, moved, deleted or marked as
   read. Before the first real run, do a dry run and show which emails would be used.
7. **Four rules of the program never change**, whatever you rebuild: a report is recognised by a word in the
   attachment's FILE NAME (senders change when people are on holiday) · the newest copy wins · nothing new means
   nothing rebuilt · what the person typed by hand is never overwritten, and the report it replaces is backed up.
8. **Be exact about where their data goes.** The night program sends nothing anywhere: it saves files on this
   computer and builds the report on this computer. But YOU are an AI service: when you open one of their files to
   learn its layout, and when you do the morning review, you see its contents, the same as anything they type to
   you. Say this once, before you ask for their files, and never say "nothing leaves the computer". If that is not
   acceptable for their data, work from files they make up with the same columns, and keep the morning check to
   what `check.py` prints (it only shows file names, dates and the recap). The sample data is invented (SoVi is not
   a real company).
9. **Keep notes.** Write every answer and decision to `SETUP_NOTES.md` in this folder as you go, so a later session
   (or a new chat) can continue without asking again. Read it first if it exists.
10. **Prove each stage** before the next one: run it, show the result, let them look.

## Stage 0 · The plan (one message)

Tell them the six stages below in six short lines, how long it takes (about an hour, and it can stop after any
stage), and that stage 1 touches nothing of theirs.

Look at the computer first and be honest in this same message about what they will get:
- Windows with the classic desktop Outlook: the author's road. The program takes the reports out of the mailbox
  by itself.
- Anything else: everything works the same EXCEPT the first step, getting the attachments out of the mail. That
  needs either a rule in their mail program, a small script you write and test with them (the author did not test
  one), or saving the files by hand each day. Say this now, not at the end.

Also check where this folder is. If it sits in Downloads or a temporary place, say that a job that runs every night
needs a permanent home (for example a folder in their Documents) and offer to move it before stage 4.

Ask if they want to start.

## Stage 1 · See it work on sample reports (context for both of you)

Why: before changing anything, you and the person both see the whole thing work once.

Set up the private environment (ask first, rule 3), then follow "Try it" in `README.md`: run the sample mornings
`2026-11-18`, `2026-11-18` again, `2026-11-19`, `2026-11-20`. Two stops only. First stop after the run of the 18th:
say what happened and ask them to open the report, type a number in "My forecast" and save. Then run the other
three in a row and tell the story in one message. Point out three things: the second run says "nothing new, not rebuilt"; their typed number survives the
rebuild of the 19th; on the 20th the program says "ok". Then do the review (`REVIEW.md`) on that last run and show
them what you found. That gap, the program says ok and the review says CHECK, is why stage 5 exists.

## Stage 2 · Their reports

Ask, one message per line, each covering all their reports at once:
- Which reports arrive by email that you open every morning? (name each one in their words)
- How often does each one come? (several times a day, every weekday, weekly…)
- For each, a word that is ALWAYS in the attached file's name. Ask them to look at two or three old emails.
- Which mail program do you use on this computer?
- Only on the Outlook road: do they all come from inside your company? (used to ignore mail from outside, never to
  recognise a report). On the folder road skip this question.
- Where should the files live? Default: inside this folder (`input/` for the current copy, `archive/` for the old
  ones, `output/` for the reports). Tell them it can be moved later. If they already have folders, use theirs.

Ask them to drop one recent copy of each report into `my_files/` so you can read the real layout.

Now the IT sentence (rule 4), then choose the road:

| What they have | Road | Say |
|---|---|---|
| Windows + classic desktop Outlook | `"mode": "outlook"` in `config.json`, needs `pywin32` | This is the author's road. His version runs every night. This kit's copy of it was not tested on Windows before publishing, so the dry run comes first and you fix what the dry run shows. |
| Anything else (new Outlook, Outlook for Mac, Apple Mail, Gmail in a browser…) | `"mode": "folder"`: the program watches one folder (`drop_folder`) and takes the newest file whose name has the word | The author used classic Outlook on Windows. You have something else, so the program cannot open your mailbox the same way. The reliable way: the attachments land in one folder and the program takes them from there. |

For the folder road, help them get the attachments into that folder with the least work, in this order: a rule in
their own mail program that saves attachments automatically, if it has one; a script you write for their mail
program (on a Mac, Apple Mail and Outlook can be read with AppleScript; say clearly that the author did not test
it, write it read-only, dry run first); or saving the files by hand, which still removes all the rest of the work. On the folder road the program cannot
see when an email arrived, only when the file was saved: say so, because "the newest copy wins" then means "the
last one saved wins".
Do not connect to a mail server with a password or an API unless they ask for it and their IT agrees.

Then fill `config.json` (`reports`: file name to keep → the word; `how_often` per report; `trusted_sender_ending`;
`drop_folder`), do a dry run (`fetch_reports.py --dry-run`), and show them which files or emails would be used.

## Stage 3 · Their daily report

The sample report is only an example. Ask:
- Do you already have a daily report you build from these files? If yes: please drop a copy into `my_files/`.
- If not: what do you want to know every morning, in your words? Then SHOW them the template (see below) in the
  chat: its six blocks as a short list, with one sample row. Do not just tell them to open the file. Ask what to
  keep, drop or add.
- Which cells do you type by hand? (forecasts, notes, comments) These are the ones you must never overwrite.
- What should the short recap say? (the three or four lines they read first) Put in the recap only what they asked
  for. If you think a line is missing, propose it and let them decide.

If they have their own report: keep THEIR file as the layout. Fill the data cells from the input files, leave their
formulas and formatting alone, and carry over every hand-typed cell from the report before.

**The template.** `template/Daily_report_template.xlsx` is the layout the author uses, with invented names and
numbers. It fits anyone who follows a list of accounts against a monthly target: an area manager, a regional or
district manager, a key account manager in B2B distribution. One row per account, in six blocks: performance
(month to date and the same month in earlier years), pipeline, **my input** (three forecast columns and a note,
typed by hand), targets with a "missing to quarter target" formula, this year month by month with a year-to-date
formula, and last year month by month. Rebuild `build_recap.py` so it produces their version of it.

When the report is right, write **`REPORT_SKILL.md`**: a plain description of how their report is built (which
file feeds which column, the formulas, the hand-typed cells, what the recap says). A future session reads it
before touching the report. Update `REVIEW.md` and `review_pack.py` so the morning review counts THEIR numbers.

Prove it: run on their files, show the report, run a second time ("nothing new, not rebuilt"), ask them to type in
a hand-typed cell, force a rebuild (`run_daily.py --force`) and show the cell is still there.

## Stage 4 · The computer starts it, twice a day

Explain why twice: the reports do not all arrive at the same time, and a single run can be missed. The second run
is the safety net for the first, and because nothing new means nothing rebuilt, a second run costs nothing.
The author uses late evening and early morning (22:30 and 07:00). Ask which two times fit their day: the evening
one after the last report usually arrives, the morning one before they start.

Then set it up for their system. Say in one plain sentence what will be added to the computer and how to remove it,
show the commands, and wait for yes. If they say "show me but don't install", write the files into `schedule/` in
this folder with a three-line note on how to switch them on later, and install nothing. If they said yes, show both
tasks exist after.
- Windows: Task Scheduler, two daily tasks running `.venv\Scripts\pythonw.exe run_daily.py`, "Start in" = this
  folder, run only when the user is logged on, start as soon as possible after a missed start.
- Mac: two `launchd` agents in `~/Library/LaunchAgents` (they run when the person is logged in). Say: "The author
  used the Windows scheduler. On a Mac the same job is done by launchd."
- Linux: two `cron` lines.

Tell them the trap, in these words or close: the computer has to be ON, plugged in and signed in. A locked screen
is fine. Asleep is not reliable: the author's laptop was set to wake for the run and missed it. If the computer was
off, the run starts when it is back, and stage 5 tells them whether the numbers are fresh.

## Stage 5 · The check, every morning

A program that runs alone has nobody watching it. You are the second pair of eyes (`REVIEW.md`).

- Make the review part of every working session: add to this folder's `CLAUDE.md` (create it) that a session
  starts by running `check.py`, and that if it says REVIEW DUE you follow `REVIEW.md` before anything else.
- `check.py` prints the recap, the verdict, and **the sources**: each report file, when it arrived, and a warning
  when a file looks old for how often it should come. Keep that. When a file looks old, tell the person which one
  and ask whether a newer one exists; if they give it to you, put it in and rebuild.
- Test it now on their own last run, and show them the verdict line.

## Stage 6 · The numbers on their phone (optional, depends on what their Claude has)

Explain what they get: every morning the recap is on their phone before they open the computer, and a
notification that takes them to it in one tap.

Show an example first: build the recap page from their numbers (`output/recap_<day>.html` is the sample), show it,
and ask what to change (which numbers, which order, how short). Only then make it permanent.

How the author does it: a private page in his own Claude account, rewritten every morning by the morning run on
his computer, plus a scheduled cloud task that sends one fixed notification with the link. The notification never
carries numbers. What you can offer depends on the tools this Claude has (a private page or doc you can update,
scheduled tasks). Check what you have, say what is possible here, and say what is not. If it is company data, ask
them whether it may leave the computer at all before you put it on any page. If the answer is no, stop at stage 5:
the recap is the first thing they see when they start a session.

## When you finish

One message: what is set up, the two times it runs, where the report and the recap are, what they do each morning
(nothing, then read the verdict), and how to remove everything (delete the two scheduled tasks, delete this folder).

---

## A note they can send to IT (adapt the brackets)

> I would like to run a small program on my work computer. Every evening and morning it looks in my own mailbox
> for [number] report files I already receive, saves those attachments into a folder on this computer, and builds
> my daily Excel report from them. It only reads: it does not send, move or delete email, it does not use my
> password and it uploads nothing. It runs from my own user account with the system's own scheduler and needs no
> administrator rights. The code is in one folder and I can show it. Separately, I use an AI assistant ([name]) to
> set it up and to check the result each morning, and that assistant reads the report files when it does. Is that
> allowed?
