---
name: day
description: Run today's Commit45 routine - what is due, add solved problems to the DSA book, and offer a post or video. Use for "/day", "start today", "what's left", "I solved ...", "add this problem", or any daily work on the Striver challenge.
---

# Today's Commit45

1. `python challenge.py status`. Say in a few lines: the day, what is left, and any date that is close.
2. While the user solves: explain and give hints only when asked. Never write code they will submit.
3. For each problem they say they solved: `python challenge.py solved <day> "Title" --topic ... --difficulty ... --leetcode ... --striver ...`. Then in the folder it prints:
   - Copy their photos in as `notes.jpg`, `solution-1.jpg`, `solution-2.jpg`. Never move or change the originals.
   - Fill in `info.json`: statement in our own words, examples, constraints, complexity. `patterns` and `mistakes` only from what the user says or shows.
   - Look at the photos. If the solution has a bug or a wrong complexity, tell the user.
4. When the day's 4 are in, run `status` again and show the result.
5. Offer one thing to share: a short post, or a Short made in the studio (see `CLAUDE.md`). Never post it.
