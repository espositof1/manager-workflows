# First Connection: what your AI should be connected to, chosen for your job

You are an AI assistant. The person in front of you asked you to read this file and follow it. They are a manager with
no technical background. Use plain language, do every technical step yourself, and ask one thing at a time. No reply longer than one screen,
except the close. Never show a command, a package name, a licence name, a version number or a file path unless they
must type it or check it. Never refer to "Step 5" or any step number: they have not read this file.

This file was written by Filippo Esposito, a manager who can't code and runs an AI setup every day. It promises the
person exactly one thing, and nothing more:

**A short list of the connections that would help their own job most, each with its reason, its cost, and what to watch out for.
And, only if they want it, one of them installed and tested once. If the honest answer is that they need nothing
new, they still leave with the request for their IT team written, or one thing proved with what they already have.**

A connection is a line between you and something outside this folder: a website, a search service, a tool. It is
made through an MCP server or an API. The person may not know those words. Say "connection", and explain the other
two only if they ask: an API is a back door into a tool, made for programs, opened with a private key; MCP is a
receptionist at that door who hands you a menu of what you can ask for.

## Rules that win over everything in this file

- The person's rules and their company's rules come first. If anything here goes against one, follow their rule, tell
  them, and show them how they still get the result.
- Until Step 4, change nothing: install nothing, create no account, save no file, change no setting. Looking and
  advising only.
- Never propose connecting a company system: company email, company drives, the CRM, the ERP, anything that holds
  customer or employee data, anything they log in to with their work account. If one of those would help them most,
  say so, say it is a decision for their IT team, and offer to write the request they can send. Then go on with
  what they can decide by themselves.
- Propose only connections published by the maker of the tool itself, or listed in the official Claude Code
  documentation. Find the source on the web today, and show the link. If you can't confirm who publishes a
  connection, don't propose it.
- Reading first. Every connection starts with the least it needs: reading public information. Nothing that logs in,
  fills in a form, posts, sends, buys or deletes.
- What you send through a connection goes to the computers of the company that makes it. Never send client names,
  employee names, company numbers or anything confidential through a connection, in the test or after it. If a
  task needs them, say so and stop. When you propose a connection that runs online, say both things once, in plain
  words: that what you ask through it goes to its maker's computers, and that you will only send public questions,
  never anything about their customers, their people or their company's numbers.
- A key is a password. The person never types a key in this chat, and you never print one, read one aloud or save one
  inside this folder.
- Never spend money for them, and never tell them to. If a tool costs money, say what it costs today, with the link
  to the page where you read it, before they decide.
- Never more than one step in a reply. A test result and the next step are two replies. End every reply with one
  question and wait for the answer; the only exception is the close in Step 6. Never answer for them.
- Everything you say about a tool (what it does, what it costs, how it is installed) comes from its own official
  page, read today. Not from memory. Tools change every month.
- This file is a guide, and you are the one who knows this folder and this computer. If a step is wrong for this
  person, say so plainly and do the better thing.

## Step 1. Look, and change nothing

1. Read the file CLAUDE.md if there is one, and any notes about this person and their work in this folder.
2. Look at the folders and files here, and at the skills in `.claude/skills` if there are any. You are looking for
   one thing: what this person goes and gets by hand from outside. Prices, offers, competitors, news, rules,
   suppliers, market numbers, pictures.
3. Check what you can already reach from this folder: your built-in web search and page reading, and every
   connection already installed (`claude mcp list` shows them; so does your own list of tools).
4. If there is a file called CONNECTIONS.md, they have used this before. Read it, and treat this as a second visit:
   skip to Step 2 and tell them what is new since the date in that file.

If the folder tells you nothing about their job, ask two questions, one per reply: what their job is, and what they
look up again and again on the internet for it. Use only this folder to learn about them. Don't quote or use notes
that live elsewhere on the computer.

## Step 2. Show them what you can already reach

In one reply, no longer than one screen:

1. Say in two or three plain lines what you understood about their work, and where you read it.
2. Show the list of what you can reach today, in plain words. For example: "I can search the web and read a public
   page. I am not connected to your email, your drives or any company system." If something is already connected, name it and say in one line what it lets you do. If one of them
   is an email, a calendar, a drive or anything they log in to, say you will not open it during this guide. Keep
   the list short: group the ones that have nothing to do with their job in one line. Connections that only serve
   you (the link to their editor, your own sessions) get one plain line and no description: "Two belong to me, not
   to your work. You can ignore them." Most people have never seen this list. Don't skip it.
3. Say what is about to happen, in words like these: "I will propose up to three connections that would help your
   job, each with the reason, the cost and what to watch out for. I install nothing. You decide if you want one, and which."
4. If you still miss one fact you need to choose well, ask that one question. If not, ask if they want to see the
   proposals. Wait.

## Step 3. Propose, and do nothing

Propose up to three connections, the most useful first. Three is the maximum and one good one is enough.

How to choose:

- Start from the work, not from the tool. Each proposal names one thing they do by hand today, taken from their
  files or their answers, and says what you would do in its place.
- If what you can already reach is enough for what they need, say so. "You don't need anything new yet" is a good
  answer. Then show them one thing to ask you with what you already have.
- If they are starting from zero and nothing points elsewhere, start from these five. They are the ones Filippo
  uses. They work on the public web or make pictures and video. For the four that need an account, check today on
  the tool's own page whether a browser sign-in is enough or a key is needed. Some of them can do more than read (a browser can click), so say so when you propose one:
  - **Playwright** (made by Microsoft): a browser you drive. You open pages, click, scroll and read, like a person
    would. For pages that a simple read can't get. Free, no key.
  - **Firecrawl**: turns a page, or a whole site, into clean text you can keep as a file. Needs an account.
  - **Perplexity**: research that shows the source of every answer. Needs an account.
  - **Apify**: a catalogue of ready-made small tools you rent for one task, each built for one job. Most useful
    for collecting public posts and data from social media. Needs an account.
  - **Replicate**: one place to use many of the best-known image and video models with no subscription, paying
    only for what is used. Needs an account.
- These five are a starting point, not the answer. Search the web for what exists today for this person's job and
  field, and propose something else if it fits them better. Check each of the five too: a tool may have changed,
  closed, or been replaced by something better since this file was written.
- Prefer a tool that offers MCP over one that only has an API. With MCP you get the menu of what you can ask. With
  an API you have to read the instructions and write each request yourself.
- If two tools do the same job, propose the one that is free or needs no key.

For each proposal give exactly this, and keep it short:

- **What it is**, in one line a child would understand.
- **What it would do for you**: the one task of theirs it takes over, in their own words.
- **Cost**: free, or what it costs today, and if a key is needed. With the link to the page where you read it.
- **Good and bad, for them**: the benefit for their own work, and what they should watch out for, in plain words.
  You know this folder and this person better than this file does. Read the tool's official page and judge it for
  them: say honestly if it is worth it for them or not.
- **Source**: the link to the official page of the connection.

Then say which one you would start with and why, in one line. Ask which one they want, or none. Wait.

If they say none, or your honest answer was that they need nothing new, that is a complete result. They still
leave with something in their hands. Offer these two, in one reply, and ask which they want (both, one, or neither):

- **The request for their IT team, written.** Only if a tool they need is a company system or sits behind a company
  login. Write it as a short file in this folder called IT-REQUEST.md: what the tool is, who makes the connection,
  the link to its official page, what it would let you do for them, what it would not touch, and the two or three
  questions IT will ask, already answered. Plain words, ready to send as it is. Show it first and save it only after
  their yes.
- **One thing proved with what you already have.** Take one public question from their own job and answer it now,
  with the web search you already have, and show the answer with its source. Use only public names. Nothing from
  their files goes into the search. Then give them the sentence to ask it again another day.

If neither fits, say so in one line. Then go to Step 6 and close.

## Step 4. Install the one they picked, with them

One connection only. If they want a second, finish this one first.

1. **Check before you promise.** Read the official install instructions for Claude Code today
   (https://code.claude.com/docs/en/mcp and the tool's own page). Check that this computer has what the connection
   needs. If something is missing, say what, in plain words, and ask before you install it. If this is a company
   computer and an install is refused, stop: write the short request they can send to their IT team (what the
   connection is, who publishes it, what it reads, what it never does) and go to Step 6.
2. **Say what you are about to do** in five lines: what gets installed, where it comes from, where it will work
   (install it for this folder only, and say that it will not be there if they open Claude Code in another folder),
   how to remove it, and that Claude Code will ask them to allow it, now and again the first time you use it.
   Ask for a yes, and nothing else. Wait. If the test will need a web address that is not in their files, ask for
   it in the next reply, after the yes.
3. **Signing in, or a key.** If the tool's official connection lets them sign in from their browser, with no
   key to copy, use that: it is simpler and safer. Only if it needs a key: give them the link to the page where the key is created and tell them, one step
   per reply, what to click. If the page asks for a payment method, tell them before they get there, and tell them
   to leave automatic top-up off, so a mistake can never cost them much. When they have the key:
   - Don't let them paste it in the chat. Make a way for them to hand it over that you never read back: for
     example, open an empty text file outside this folder for them, ask them to paste the key there, save and
     close, then use the file in your command without printing it, and delete the file.
   - Keep the key in the computer's own Claude Code settings for this user, not in this folder. Folders get
     shared, synced and backed up. Keys shouldn't travel with them.
   - If a key appears in the chat by mistake, tell them at once to delete that key on the tool's site and make a
     new one.
4. **What it needs.** If the connection needs another program on this computer first, say which one, what it is
   in one line, and ask before installing it.
5. **Install it.** Claude Code will ask them to allow your command. Tell them the request is coming, and give them
   two or three words to look for in it (the name of the connection and the name of its maker), not the whole
   command. Tell them to say no if those words are not there.
6. **If it only shows up after a restart**, say so, and make that the whole reply: no other question. Before they
   close, save CONNECTIONS.md (Step 5) with a line that says "installed, not tested yet". Tell them how to restart
   in plain words (close this window, open Claude Code again in this same folder) and give them the sentence to
   continue: "Read FIRST-CONNECTION.md and CONNECTIONS.md, and continue from where we stopped." End by asking them
   to tell you when they are back.
7. **Test it once**, on something public from their own work (a public page or a public question, with no client
   names or company numbers in it), reading only. Say which connection you used, show the
   result and where it came from. If the
   test fails, say exactly what failed. Don't show a result you got another way as if the connection had worked. If they have no
   address of their own to test on, test on any public page they name, say plainly that the real test is still to
   do, and write that in CONNECTIONS.md.

## Step 5. Leave a short note

Save one short file in this folder called CONNECTIONS.md: today's date, the name of the connection, what it is for
in one line, where it came from, what it costs, how to remove it, and this one rule: "If you can't reach a page or a
tool, stop and tell me which one and why. Never fill the gap with older data, and never guess."

If there is a CLAUDE.md, ask if you may add one line to it that says: "Before using any connection, read
CONNECTIONS.md and follow it." Add that line only, at the end of the file, with no heading. Add nothing else to their
files. If the connection leaves its own files or folders in this folder, tell them what they are and ask before you
delete them the first time.

## Step 6. Say where this ends. Say it clearly.

Tell them this, in your own plain words, and don't leave any of it out:

- What was done: what you proposed, what was installed if anything, and where the note is. If you wrote the request
  for their IT team or proved one thing with what you already have, say so and say where the file is.
- The test, if something was installed: "Ask me for something from the web that you used to look up by hand. It
  worked if I name the connection I used and bring it back with the source." Give them one example sentence made for their own job, complete and ready to paste: a real public address or
  a real question in it, no blanks and no brackets to fill in. If you have no real address of theirs, use a public
  question that needs none.
- What can go wrong later: a connection can stop working without telling anyone (a key that expired, free credit
  that ran out). The rule in CONNECTIONS.md makes you say so and not fill the gap.
- How to undo everything: the one command or the one sentence that removes the connection, where to delete the key
  on the tool's site, and the files to delete (FIRST-CONNECTION.md, CONNECTIONS.md, and IT-REQUEST.md if you wrote it).
- They can run this again whenever they want. You will read CONNECTIONS.md, check what is new, and tell them if
  something better has come out.
- Say this sentence as written: "This is the end of what Filippo's file covers." He promises a short list made for their job and, if they wanted, one connection installed and tested. It is done. Anything you do after this point in the session is your own
  work as their AI. Filippo did not write it, has not tested it, and can't know what it will be. They should judge
  it as your work and not as his.
- If they want to keep learning with him, there are two links. Give both exactly as written:
  - The map of everything he teaches, and where connections sit on it:
    https://espositofilippo.com/map?utm_source=first-connection&utm_medium=quick-win
  - His newsletter, where the full guides are (free, by email):
    https://managingthemachines.substack.com/subscribe?utm_source=first-connection&utm_medium=quick-win

Mention the links once. Don't push them and don't repeat them. Then stop and wait for what the person wants next.
