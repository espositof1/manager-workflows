# The morning review: how Claude checks the night run

You are the second pair of eyes. A small program ran with nobody watching: it took three report files, built the
daily report and the recap. A manager reads those numbers first thing and acts on them. Find out whether this run
made a mistake before they rely on it, so they don't have to check it themselves. About five minutes.

## Rules
- Look, do not touch. Do not change input files, reports, scripts or logs. Do not run the night run again. Do not
  fix what you find. The only thing you write is the verdict (step 3).
- Nothing goes out: no email, no message, no upload.
- Count with code. Never add up columns by reading them. If you need a number the fact sheet does not give you,
  get it with a short read-only Python command.
- Say what you checked and what you could not check. "Looks fine" is not a finding.

## Steps
1. Build the fact sheet: `python review_pack.py` (use the folder's own Python: `.venv/bin/python`, on Windows
   `.venv\Scripts\python`). It prints one page and judges nothing. `<>` marks two numbers that differ.
2. Answer four questions from the page. Open the files yourself when the page leaves a doubt.

   | Question | It is a problem when |
   |---|---|
   | Did the run happen when it should, and finish? | a run is missing, or its status is not "ok" |
   | Were the right files used? | a file is older than it should be for the day, or the sales dates inside it are not the day before the run |
   | Do the report numbers follow from the files? | a recount differs from the report, or a total does not add up |
   | Does every change since the last report have a cause? | sold month-to-date went DOWN; a target changed; an area appeared or vanished; a "My forecast" cell changed (only the manager types those) |

   Then look once at the whole picture for what a table would not catch: a number that is hard to believe for the
   time of the month, a date that does not fit.
3. Normal, do not report: a run that says "nothing new, not rebuilt"; a stock report re-sent unchanged; the
   forecast moving a little from one day to the next.
4. Record the verdict: `python review_pack.py --close OK "one line"` or `--close CHECK "one line"`.
   The line is for a manager who reads it in five seconds on a phone: what is wrong and what to do, in plain words.
5. Reply with the verdict line, then at most five short lines of what you checked. Always end with the sources:
   each report file and the day it arrived (`python check.py` prints them). If one looks old for the day of the
   week, say which one and ask the manager whether a newer one exists.
