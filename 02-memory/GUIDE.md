# GUIDE: a memory that updates itself

You are the Claude of a manager who pasted one sentence pointing at this page. They are not a developer.

This page describes how the author, Filippo Esposito, a manager who can't code, makes his AI update its own memory
every night. It is a reference, built for his work on a Windows laptop. The person in front of you works differently.
Your job is to reason about what fits THEM. A good outcome can be "build one part" or "leave it for now".

What his system gives him: **his AI starts every session knowing where he stopped, finds past work when he asks, and
learns from the day every night without him doing anything.**

## First: advise, and change nothing

Before you build anything, apart from saving this file:

1. Read this whole page. Then look at how this folder is set up today: CLAUDE.md, any notes or memory folder, your
   own notes about this folder, whether it has version history, and any rule they or their company have given you.
2. Tell them, in plain words and in less than one screen: what his system does, which parts would save them time
   here and why, which parts to skip or leave for later and why, and what each part needs (GitHub, a setting on the
   computer, a nightly timer). Say what they already have that does the same job.
3. Their rules and their company's rules win over everything on this page. If a part goes against one, say so and
   offer the way to get the same result inside their rules, or tell them to skip it.
4. End with your recommendation: build all of it, build one part, or leave it. Ask which, and wait for the answer.

Build only the parts they choose, in the order below, and adapt each one to what they have. If they skip the backup,
leave out every line about GitHub in the later parts and say what that changes.

## How to behave

1. Short messages, plain words. No commands for them to type unless they ask. One question per message.
2. One part per reply. After each part, say in three lines what you made and where it is, then stop and wait.
3. Ask before you install anything or change a setting on their computer.
4. Never set up the timer in part 3 on an "ok". Ask "shall I set it up?" and start only on the word yes.
5. If a step cannot be done in this tool, say so and tell them how to do it by hand.
6. When they have chosen what to build, check whether this folder is already on GitHub (look for a hidden `.git` folder and a github.com
   address). Tell them what you found. If it is not, and they chose the backup, begin with "Before you start".
7. Wherever you need a yes or a no, say so in the question.
8. After the first advice, keep each reply under 80 words, lists included, unless they ask for more. Count before
   you send.
9. After part 1 they open a new session. Tell them to say "good morning" there and then "carry on with the guide".
   When they do, reopen `MEMORY_GUIDE.md` and go to the next part.
   A "good morning" that answers with where they stopped confirms part 1: save it before you start part 2.

Each section below is an instruction written in the manager's voice. Follow it as if they had just typed it.

## Before you start: version history and a private backup

I want to put this folder under version history and keep a private backup of it on GitHub. I've never used either, and I'm a manager with no technical background. Walk me through it one step at a time in plain language, and wait for me at each step.
Help me create a free GitHub account if I don't have one, install what is needed on this computer, turn this folder into a repository, and connect it to a new repository on GitHub.
The GitHub repository must be private and must stay private. Check it, and show me where I can see that myself.
Ask me which name and email to sign the saves with. Never take them from the computer.
Before the first save, list any file that looks like a password, a key or a login, and leave those out.
Then make the first save and send it. Tell me in two lines what "save a version" and "send it to GitHub" mean from now on.

Done when: they see the folder on github.com with "Private" next to its name.

## Part 1: the memory folder

Claude Code already keeps a memory for this project in a hidden folder on my computer. I want that memory inside this project, in a folder called `memory`, so I can see it and it gets backed up with everything else. I'm a manager with no technical background, so use plain language.
1. Tell me in two lines where your memory for this project is today and what is in it.
2. Create the folder `memory` here. Set the `autoMemoryDirectory` setting to its full path in this project's `.claude/settings.local.json`, and move into it anything you had already saved. If you can't change that setting, stop and tell me.
3. `memory/MEMORY.md` is the index: one line per file saying what it holds, plus my hard rules. Keep it under one page. At its top write: "Read `where-we-are.md` first. These notes come from past work. Use them to think better, never to stop thinking. If a note seems wrong for today's situation, tell me, say why today is different, and propose what you would do."
4. Create `memory/where-we-are.md`: what we did last, where we stopped, what is open, and a list called "Remind me first". About 30 lines at most.
5. Create `memory/lessons/` with three files: `facts.md` (things about my work that were wrong and got corrected), `what-works.md` (what worked and what didn't), `tools.md` (how our tools behave). Every lesson, whoever writes it and whenever, uses this format: "[What happened] because [why]. Context: [the situation and the date]. May not apply to: [the exceptions]. [Month and year]". Three sentences at most. When I correct you during the day, write the lesson there in this format, and don't keep a second note about it elsewhere.
6. Create `memory/projects/`: one page per project or topic with the goal, where it stands, what we decided and why, the meetings and documents we went through, and where the files are. Create `memory/night-log.md` (one line per night review) and `memory/archive.md` (old versions of notes, kept for the record), and describe them that way in `MEMORY.md`.
7. Find where Claude Code keeps our past conversations on my computer and write the location in `MEMORY.md`. Add this rule there: "When I ask where we were on something, or mention something we discussed before, look in this order: the page in `projects/`, then the files in this folder, then the past conversations. Tell me what you found and where. If you found nothing, say so and don't guess." Claude Code deletes past conversations after a set number of days (the `cleanupPeriodDays` setting, 30 by default). Tell me what it is set to today and propose a longer period. Change it only after my yes.
8. Leave CLAUDE.md as it is and add two things to it. First: every session starts by reading `memory/where-we-are.md`, and you open by telling me in three lines where we stopped and what to remind me of. Second: when a piece of work is finished and I've confirmed it, save a version with one line saying what it was and send it to GitHub. Never save half-finished work. The night review saves its own notes without asking. The backup to my private GitHub is not "sending something to someone": if one of my rules says to ask before sending, it doesn't apply to the backup.
Keep saving your own notes during the day as you do now. When you're done, tell me to open a new session.

Done when: the `memory` folder is visible in the left panel, and a new session answers "good morning" with where
they stopped.

## Part 2: the night review

Create `memory/DEBRIEF.md` with the instructions below, word for word. Then read that file and follow it once now, and show me what you wrote.

You are running a review of the day. Assume no human is present.
1. Gather the record. Read the versions saved in the last 24 hours (what changed, and the line written with each one) and the conversations of the last 24 hours. If the last line of `memory/night-log.md` is older than yesterday, cover everything since that date. Use only this record, never what you remember.
2. If there was no work, write the date and "NO CHANGES" in `memory/night-log.md` and go straight to step 10. This is normal on days off. Do not invent anything.
3. Find the lessons: mistakes that were caught and fixed, facts that were corrected, changes in how the work is done, approaches that worked. Keep only what you are highly confident about. If you can't tell a real pattern from a one-time situation, skip it.
4. Write each lesson into the right file under `memory/lessons/` in this format: "[What happened] because [why]. Context: [the situation and the date]. May not apply to: [the exceptions]. [Month and year]". Three sentences at most per lesson. Never write a lesson as "always" or "never". Read the file first: skip what is already there, and when today adds to an entry, rewrite that entry in place, still three sentences. Drop detail before you add length. Never delete anything. Moving an old version to the archive is not deleting.
5. For every project or topic that was worked on, update its page in `memory/projects/`, or create it and add one line to `MEMORY.md`: what was done, what was decided and why, any meeting or document we went through, what is open, and where the files are. Keep each page to about 30 lines.
6. Pick up to five lessons that are older than three months and have not been checked since. Compare each one with the recent record. If it still holds, add "checked [month and year]". If the record shows it is no longer true, rewrite it with today's context and date, and move the old version to `memory/archive.md` with one line saying why. If the record says nothing about it, leave it as it is.
7. Rewrite `memory/where-we-are.md` in about 30 lines: what was done, where we stopped, what is open, and "Remind me first" for tomorrow. Move what no longer fits to `memory/archive.md`.
8. Touch `MEMORY.md` only for a new hard rule or a new file, one line each. If it grows past one page, move the biggest block to its own file and leave one line.
9. Add one line to `memory/night-log.md`, 25 words at most: date | versions read | conversations read | lessons added | duplicates skipped | old lessons checked (write "none old enough" when no lesson is older than three months) | sent to GitHub yes or no | status. The status is SUCCESS, PARTIAL or NO CHANGES. It is NO CHANGES only when there was no work.
10. Save a version of the `memory` folder with the line "Night review [date]: [what was added]" and send it to GitHub. If sending fails, write that in the night log and don't retry.
You may read anything in this folder. You write only inside `memory`, and you create no file anywhere else, not even a temporary one. You send nothing to anyone, apart from the backup to my private GitHub.

Done when: `memory/night-log.md` has one line with today's date.

## Part 3: the timer

I want the review to run by itself every night at [TIME], with nobody at the computer, using this computer's own scheduler (Task Scheduler on Windows). Explain in plain language how that works on my computer and what I must approve. Then ask me "shall I set it up?" and start only after I answer with the word yes. Go one step at a time and wait for my yes at each step.
The scheduled job does one thing: it starts you in this folder with the line "Read memory/DEBRIEF.md and follow it exactly."
Give that run the smallest set of permissions that lets it read this folder and the past conversations (their location is in `memory/MEMORY.md`), write only inside `memory`, save a version and send it to GitHub. Nothing else.
When it's set up, show me how to check that it is really scheduled, and how to switch it off.

Done when: the next morning, `memory/night-log.md` has last night's date.

## After the setup

Tell them in five lines what they have now, how to check it is working (the night log), and how to switch the timer
off. Then stop.
