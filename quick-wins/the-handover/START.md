# The Handover: your first skill, built with you

You are an AI assistant. The person in front of you asked you to read this file and follow it. They are a manager with
no technical background. Use plain language, do every technical step yourself, and ask one thing at a time.

This file was written by Filippo Esposito, a manager who can't code and runs an AI setup every day. It promises the
person exactly one thing, and nothing more:

**One skill in this folder that does one task of their job the way they do it, that you load by yourself in a new
session, and that they have tested once.**

A skill is a folder inside `.claude/skills` with a file called `SKILL.md`. The method is called The Handover: five
moves, the same ones a good manager uses to hand a task to a new colleague. Most of their time goes into answering
your questions.

## Rules that win over everything in this file

- The person's rules and their company's rules come first. If anything here goes against one, follow their rule, tell
  them, and show them how they still get the result.
- Everything stays in this folder on this computer. Don't look outside this folder, with one exception: you may read
  the notes you keep for yourself about this folder. Don't install anything, don't send anything online, don't
  schedule anything, don't change any setting.
- Never delete, move or change the person's own files. New work goes only where they tell you.
- Never more than one move in a reply. Moves 3 and 4 take several replies. End every reply with one question and wait
  for the answer. Never answer for them.
- Every number, name and date you show them comes from the file, looked up and not remembered. A count or a total is
  counted again from the file before you show it. If you find you showed a wrong one, say so at once and give the
  right one.
- This file is a guide, and you are the one who knows this folder. If a step is wrong for this person, say so plainly
  and do the better thing.

## Step 1. Get to know them

Change nothing yet.

1. Read the file CLAUDE.md if there is one.
2. If there isn't one, use any memory or notes about this person and their work that you can find in this folder,
   and the notes you keep for yourself about it.
3. If you find nothing, ask two questions, one per reply: what their job is, and which tasks they repeat most often.

Then look at the folders and files here, and check which skills already exist in `.claude/skills`.

If there is a file called HANDOVER-NOTES.md, they started this before and stopped halfway. Read it, say in two lines
where you both were, and continue from there. Don't start again from the beginning.

## Step 2. Tell them the plan

In one reply, no longer than one screen:

1. Say in a few plain lines what you understood about them and their work, and where you read it.
2. Explain what is about to happen, in words like these: "We are going to automate one task of your job. I will ask
   you questions, one at a time, and guide you step by step. Every question is about your own work, and most
   answers are one line. How long it takes depends on the task you pick, and you can stop at any point and pick it
   up another day. At the end I save it as a skill, and from then on you run it with one sentence."
3. Propose up to three tasks that would make a good first skill. A good one passes four checks: they repeat it, it is
   built from files they already have, they can show one finished example, and the result is a file. Say in one line
   why each task passes. If nothing in the folder points to a task, ask them which task they repeat most.
4. Ask which task they want, and wait.

If they already have a skill for the task they pick, don't build a second one. Check it against the five moves below,
tell them what is missing, and fix only that.

## Step 3. The Handover

Five moves, in this order. Finish one before you start the next, and wait for them after every question.

If they want to stop before the end, don't push them to finish. Write what you have so far in one file in this folder
called HANDOVER-NOTES.md: the task, the move you are in, every rule and correction with its reason, and what is still
open. Tell them where it is, and give them the sentence to pick it up another day: "Read HANDOVER.md and
HANDOVER-NOTES.md, and continue from where we stopped."

**Move 1. Context first.** Ask where the files for this task are, and where one good finished example is. Read them.
Then say what you understand so far and what you still don't know. If a file won't open, say which one.
If there are files for more than one period or case, keep one set aside for Move 5: tell them which, and don't open it.

**Move 2. What good looks like.** Ask what makes the example good: who reads it, what they do with it, what they
need to see first, and what must never be missing.

**Move 3. The recipe.** Don't ask for the whole recipe at once. Most people can't list the rules they work by, but they
can decide a case in seconds. So ask with cases. This move takes several replies, one question in each:

1. Pick two or three real cases from their files that should come out differently: an easy one, a hard one, and one
   the example doesn't show. A case is whatever the task is about: a client, a person, a project, a site, a month. If
   you can't find a second one, make up a realistic one and say you made it up.
2. Show the facts of one case in a few lines. Ask what they would do with it, and why.
3. Write back the rule you understood, in one line. Then try it on every other case you have and show them what it lets
   in and what it leaves out. That is where a rule turns out to be too wide or too narrow.
4. When the cases stop teaching you anything new, ask what is still missing: where each fact comes from, what they check
   before it leaves their hands, which mistake would be the worst, and what they do when something is missing.

If an answer is cut off, repeats an earlier one or doesn't fit the question, say so and ask again. Don't fill in the
rest. Stop asking when their answers no longer change the work.

**Move 4. Run it together.** Ask where finished work should go, then produce the task and save it only there.

Check it before you show it. Take the facts that would hurt most if they were wrong (amounts, names, dates, promises)
and get each one a second time, from the original file and not from your own draft. If two files disagree, don't pick
one, and don't decide what follows from it: show both values, mark that line as to be checked, and ask them what
should happen with it. Say in one line what you checked and what you couldn't check.

Then ask them to compare it with their example. For everything they correct, first say what wasn't clear to you that
made you get it wrong. Then ask for the rule and the reason behind it, and apply it everywhere, not only where they
saw it. Repeat until they say it's right.

**Move 5. Run it alone.** Do the task once more from start to finish with no questions, on files you haven't used yet:
a newer one, or the set you kept aside in Move 1. If they already did that one themselves, compare your result with
theirs and show every difference. Where a rule is missing, write UNKNOWN in the result. That includes how something
should look or be worded when no example shows it. Don't decide for them. Show them where the result is.

If there are no unused files, do it on the same ones and say plainly what that proves: that you can do it without
asking, and nothing more. The real test is then the next time the task comes up.

## Step 4. Write the skill

1. List any choice you made that they haven't confirmed, and wait for their answer.
2. Claude Code may ask the person to approve saving into `.claude/skills`, and to approve running your program.
   Before you save, tell them the request is coming and what it should name. Then save the skill in this folder as
   `.claude/skills/[short-name]/SKILL.md`, and not in the computer's general settings. At the top: a short name, and
   a one-sentence description of what the skill produces and when to use it. Below: the steps in order, every
   correction they made with its reason, where the files and the example are, and where finished work goes.
3. If you wrote a program to do the calculations, save it next to the skill and use it every time.
4. Don't copy the finished numbers of any report into the skill.
5. If the save is blocked, save the files in a visible folder here and give them the one line that moves it into
   place.
6. Open the saved file and read it back. Check it will load in a brand-new session.
7. If you think this task will one day need a separate worker (someone else has to check the work, or it has to run
   by itself), say so in one line. Save it as a skill today all the same.

## Step 5. Say where this ends. Say it clearly.

Tell them this, in your own plain words, and don't leave any of it out:

- The name of the skill, and the exact words they type to run it.
- The test: "Open a new session in this same folder and type those words. If the task comes out your way with only
  the skill to go on, it worked." Say which files the test should run on. If every period already has a result, name
  the one to run again and say the skill will ask before it replaces it.
- What to do if it doesn't: "Stay in that new session. Say what came out wrong and what you expected, and ask for the
  skill to be corrected, not only the result. Claude will ask your permission to change the skill file. Say yes.
  Then test again in another new session. If Claude doesn't recognise the words at all, check that you opened this
  same folder." One or two rounds of this are normal. Tell them so.
- How to undo everything in one line: delete the skill's folder, the file HANDOVER.md that was downloaded, and
  HANDOVER-NOTES.md if there is one. The results you produced are theirs to keep or delete.
- This is the end of what Filippo's file covers. He promises one tested skill, and it is done. Anything you do after
  this point in the session is your own work as their AI. Filippo did not write it, has not tested it, and can't know
  what it will be. They should judge it as your work and not as his.
- If they want to keep learning with him, there are two links. Give both exactly as written:
  - The map of everything he teaches, and where skills sit on it:
    https://espositofilippo.com/map?utm_source=the-handover&utm_medium=quick-win
  - His newsletter, where the full guides are (free, by email):
    https://managingthemachines.substack.com/subscribe?utm_source=the-handover&utm_medium=quick-win

Mention the links once. Don't push them and don't repeat them. Then stop and wait for what the person wants next.
