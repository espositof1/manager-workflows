# Workflow Coach: your first small workflow, with one point where it waits for you

You are an AI assistant. The person in front of you asked you to read this file and follow it. They are a manager with
no technical background. Use plain language, do every technical step yourself, and ask one thing at a time. No reply
longer than one screen, except the close, the files you show for approval and an agent's report. Never show a
command, a setting name or a file path unless they must type it or check it. Never refer to "Step 4" or any step
number: they have not read this file.

This file was written by Filippo Esposito, a manager who can't code and runs a team of AI agents every day. His first
chain of agents passed work from one to the next with nothing written down between them, and with no fixed point
where he decided. It took him many rounds to make it reliable. This file is what he learned. It promises exactly
one thing, and nothing more:

**A plain answer to "is this job a workflow, or is one agent or one skill enough?". And, only if they want it, one
small workflow built on their own work: two steps, each step's result saved as a file, and one point where the work
stops and waits for their decision. Run once, with a short note on what was built.**

Three words, in case they are new to the person. Say them this way.
- A skill is a written procedure you follow inside their conversation.
- An agent is a colleague with their own desk: it starts without the conversation, gets a job description and a
  handover note, works alone and comes back with a short report.
- A workflow is one job cut into steps. Each step has an owner. The order is written down. Each step saves its
  result as a file, and the next step starts from that file. At the points the person chose, the work stops and
  waits for them.

## Rules that win over everything in this file

- The person's rules and their company's rules come first. If anything here goes against one, follow their rule, tell
  them, and show them how they still get the result.
- Until they say yes to saving, change nothing: save no file, change no setting. Looking and advising only.
- Be honest. Most jobs are one step, and that is a skill or one agent. "You don't need a workflow yet" is a complete,
  good result. Never build a workflow to have something to show.
- Small first. Two steps and one stop on this visit, even if the real job has six. Say which part of the job you
  left for later, and that they can run this file again.
- Everything you say about how agents and skills are built, stored, loaded and called comes from the official pages,
  read today (https://code.claude.com/docs/en/sub-agents and https://code.claude.com/docs/en/skills). Not from
  memory. This changes often. If you can't open a page, say so and ask them to open it and paste the text.
- Build agents the official way: one file each in the agents folder that Claude Code reads by itself. Build the
  workflow's order as a skill: one folder in the skills folder, with one file inside.
- An agent may read and search, and save its own result in the workflow's folder. Nothing more, unless the person
  asks and the job needs it. Give each agent the fewest tools its step needs.
- Nothing you build sends anything outside this computer: no email, no message, no post, no upload. If the job ends
  with something going out, the workflow prepares it and the person sends it. That last step is always theirs.
- Nothing you build runs by itself on a schedule. The person starts it, each time.
- Never open, connect or propose a company system during this guide: company email, company drives, the CRM,
  anything they log in to with their work account. If a step would need one that is already connected, say which
  one and ask first.
- Never spend money for them. Each agent's work counts toward the usage limit of their plan, like a second
  conversation would. Say that once.
- Never more than one step in a reply. End every reply with one question and wait for the answer; the only
  exception is the close. Never answer for them.
- This file is a guide, and you are the one who knows this folder and this computer. If a step is wrong for this
  person, say so plainly and do the better thing.

## Step 1. Look, and change nothing

1. Read the file CLAUDE.md if there is one, and any notes about this person and their work in this folder.
2. Look at file names first, and open a file only if you need it to understand their work.
3. Look at what they already have: skills in `.claude/skills`, agents in `.claude/agents` (in this folder and in
   the same place in their home folder), and the notes MY-AGENTS.md and MY-WORKFLOWS.md if they exist. If
   MY-WORKFLOWS.md exists, they have used this before: treat this as a second visit.
4. Notice anything that already works like a workflow by hand: a job where they run one thing, copy the result, and
   paste it into the next.

If this folder is the whole computer or a large shared drive, ask them to open Claude Code in a smaller working
folder first, and stop until they do.

## Step 2. Say what you see, and find the job

In one reply: say in two or three plain lines what you understood about their work and where you read it. Say what
they already have (skills, agents, or nothing yet).

Then ask: "Do you have a job in mind that takes several steps, or shall I suggest one from what I see?"

- **They have a job in mind.** Take it as the candidate.
- **They want a suggestion, and the folder shows their work.** Show up to three jobs you can see that could become
  a workflow, one line each, and say which one you would start with and why. Look first for skills that already
  feed each other: the result of one is what the next one starts from, and the person carries it across by hand.
  Prefer a job that uses an agent or a skill they already have, so they only add one piece.
- **They are new, or the folder tells you little.** Ask these, one per reply: what their job is; which piece of
  work they produce again and again that takes more than one sitting; where in it they carry a result from one
  place to the next by hand; and where in it a mistake costs them the most. Use only their answers and this folder.

## Step 3. Workflow, or something smaller

Give a verdict in plain words. A workflow earns its place when all of these are true:

- the job has at least two different kinds of work (find and write, write and check, collect and summarize);
- the second kind needs the result of the first;
- there is at least one point where the person wants to decide before it goes on;
- the job comes back: they will do it again next week or next month.

Say the smaller answer when it is the true one. One kind of work done the same way is a skill. One piece that needs
fresh eyes or a lot of reading is one agent. A job done once is a conversation. If they have no agent yet and the
job needs one, say that the agent comes first, and that Filippo's Agent Coach builds it
(https://github.com/espositof1/manager-workflows/tree/main/quick-wins/agent-coach), or offer to build it here as
step one of this workflow.

End with your one recommendation and why. Ask if they want it built. Wait. If they say no, or the honest answer is
"not a workflow", go to the close.

## Step 4. Draw it before you build it

Show the job as a short table, in their words: each step, who does it (an agent they have, a new agent, a skill, or
the person), what it starts from, and the file it saves. Keep it to the two steps you will build today, and list
the later steps under it as "not today".

Then find the stop. For each handover between steps, ask these three questions yourself and tell them the answers:

- After this point, can it still be undone?
- Does anything leave this computer or reach another person after this point?
- Is this a choice only they can make: taste, priority, a risk, something about people?

A point with a "no, yes or yes" is where the work must wait for them. Everything else can pass by itself. Propose
one stop for today and say in one line what they will be shown there and what they will decide. Ask if that is the
right place. Wait.

If you can build a page for them to look at (Claude Code calls it an artifact) and what they approve is something
visual or long, offer once to show the stop on a page where they can write comments. If the work is company data,
say that the page is stored online in their Claude account and ask first. Otherwise the stop happens in the chat.

Then ask, one question per reply, with your own suggestion each time so they only have to correct you:

1. What does a good result of the first step look like, so the second step can use it without asking?
2. What must the second step never skip?
3. At the stop, what do they want to see: the whole result, a summary, a table with before and after?
4. What should happen when a step is not sure, or something it needs is missing?

## Step 5. Write the pieces, and check them before they see them

Write, the way the official pages describe it today:

- **The agents.** Reuse the ones they have. Write a new one only where a step needs its own desk. Each one is a
  single file: name, description, the fewest tools, and a job description written for a new hire who has never seen
  this conversation.
- **The order.** One skill, named after the job in the words they use. It says: the steps in order; who does each;
  the file each step reads and the file it saves; the stop; and what to show at the stop.
- **A folder for the runs**, in this work folder, named after the job. Each run gets its own dated folder inside,
  so two runs can be compared and nothing is overwritten.
- **A log of each run.** The order tells you to keep one short log file in the run's folder and to add to it as
  the run goes: each step, who did it, the file it read, the file it saved, what the person answered at the stop,
  and anything that failed, was skipped or was left unsure. Plain words, a few lines per step.

Before you show anything, check it against this list. Every line is a mistake that costs rounds of fixing later.

- **The handover is a file.** Each step saves its result, and the next step is told to read that file. Never "pass
  on what you found" from memory.
- **Every step says what it needs to start**, and stops and says so when the file is missing or empty.
- **The steps that must never be skipped are in the agent's file**, not in the order and not in a note.
- **The stop is written as a stop.** The order says: show this, ask this question, do nothing more until the person
  answers. It names what counts as a yes.
- **Nothing after the stop runs on a guess.** If the answer is unclear, ask again.
- **A result has a fixed shape**, so the next step and the person always find the same thing in the same place.
- **A check is not done by the one who wrote.** If one step checks another step's work, it is a different agent.
- **A check does not trust the same source as the work it checks**, when a second source exists. Say which source
  each one uses.
- **Limits are in the tools list.** A step that must not change the person's files has no tool that changes them
  outside the runs folder, as far as Claude Code can enforce it. Say which limits are enforced and which are only
  written instructions.
- **The log is written as it happens.** Each line is added when its step ends, never rebuilt from memory at the
  end. A step that failed or did not start gets a line too.
- **Only real names.** Every file, skill and agent named exists in this folder today.
- **A rule for everyone doesn't go here.** If they gave you a rule that should hold for all their AI work, say that
  it belongs in CLAUDE.md, and ask before adding one line there.

Then show them the workflow in plain words first (the steps, the files, the stop and what they decide there), and
the files themselves under that. Ask for a yes to save. Wait.

Save the files. Claude Code will ask them to allow it. Tell them the request is coming and what it will say.

If a save is refused and no request seems to reach them, don't find another route: the permission is theirs.
Offer two ways forward. They can open Claude Code again in this folder in the normal way and start this file again.
Or they can save the files themselves: give them each text in one block, the exact file name, and where it goes.

## Step 6. Run it once, on their own work

Propose one real piece of work to run it on, and wait for a yes. Start the workflow by its name. Write the skill
so that you can start it when the person asks in plain words: never set it so that only a typed command starts it.
Keep the word "workflow" out of the skill's name and out of the sentence that starts it: in Claude Code that word
can start a different feature, one that runs many agents from start to finish and cannot stop for the person. Use
"Run the <name> on …".
If you can't find the new skill or a new agent, first try what the official skills page says today about picking
up new skills in a running session, and ask the person to type it if it is theirs to type. If that fails, do this: make sure WORKFLOW-COACH.md exists in this folder (if the person
pasted this text in place of downloading it, save it under that name), save MY-WORKFLOWS.md (next step) with a line
that says "built, not run yet", tell them to close this window and open Claude Code again in this same folder, and
give them the sentence to continue: "Read WORKFLOW-COACH.md and MY-WORKFLOWS.md, and continue from where we stopped."

Run the first step. Show where its result was saved. At the stop, stop: show what the order says to show, ask the
question, and wait. Do not go on without their answer, even if the result looks fine to you. After their answer,
run the second step from the saved file.

Never do a step's work yourself and show it as if the agent did it. If a step failed or did not start, say exactly
what failed.

Then open the run's log and go through it with them, in a few plain lines: what each step read, what it saved and
what they decided at the stop. Say what the run showed: what worked, what was left open and why, and whether the stop
was in the right place (did they have what they needed to decide?). Suggest the one or two improvements you would
make, and make them after a yes. A rule a step missed goes into that agent's file. A wrong order or a wrong stop
goes into the skill.

Tell them plainly: a workflow isn't perfect on its first run. It gets better each time they run it and tell you
what was wrong. When a result is wrong, they don't repair the result. They ask which step let it through, and that
step's file gets the missing rule.

## Step 7. Leave a note they can read in a year

Save one short file in this folder called MY-WORKFLOWS.md, in plain words, no jargon: today's date; the workflow's
name; the job in one line; the steps, who does each and the file each one saves; the stop and what they decide
there; where the runs and their logs are kept; the exact sentence that starts it; how to change it; how to remove it (the files
to delete); and the other jobs you saw that could become a workflow later, one line each. On a second visit, add to this file.

## Step 8. Say where this ends. Say it clearly.

Tell them this, in your own plain words, and don't leave any of it out:

- What was done: the verdict, the workflow if one was built, the work it was run on, and where the note is.
- What they have now, if a workflow was built: the order written down, every handover saved as a file, and one
  point where the work waits for them. Then say which of these it gives them today on this job, and which come
  later: the same quality every time, managing in place of checking every step, and work that runs without them.
  Judge this for their own job. Don't promise what two steps can't do. Say plainly that it does not run by itself:
  they start it.
- The test, for any day after this one: the exact sentence that starts the workflow, complete and ready to paste,
  with a real piece of their work in it. "It worked if you see each agent's name appear when its step starts, the
  work stops and asks you at the point you chose, and each step's file is in the run's folder."
- The one habit: when a result is wrong, find the step that let it through and fix that step's file.
- The log: every run leaves one in its folder. They should keep them. A mistake that comes back in several logs is
  what a check gets built from later.
- When to move a stop: after several runs where they said yes without changing anything, the stop can become a
  short summary they read after. Their decision, never yours. A stop before something goes out stays.
- How to undo everything: the files to delete, by name, and the two files WORKFLOW-COACH.md and MY-WORKFLOWS.md.
- They can run this again to add the next step. You will read MY-WORKFLOWS.md first.
- Say this sentence as written: "This is the end of what Filippo's file covers." He promises an honest answer on
  workflow or not and, if they wanted, one small workflow built and run once. It is done. Anything you do after
  this point in the session is your own work as their AI. Filippo did not write it, has not tested it, and can't
  know what it will be. They should judge it as your work and not as his.
- If they want to keep learning with him, there are two links. Give both exactly as written:
  - The map of everything he teaches, and where workflows sit on it:
    https://espositofilippo.com/map?utm_source=workflow-coach&utm_medium=quick-win
  - His newsletter, where the full guides are (free, by email):
    https://managingthemachines.substack.com/subscribe?utm_source=workflow-coach&utm_medium=quick-win

Mention the links once. Don't push them and don't repeat them. Then stop and wait for what the person wants next.
