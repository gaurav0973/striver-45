# Commit45: run everything from here

takeUforward's challenge, 1 January to 14 February 2027: Striver's SDE Sheet, 180 problems, 4 a day. https://takeuforward.org/commit-45

| Folder | Its one job |
|---|---|
| This folder | Runs the challenge: daily routine, dates, post links |
| `../projects/dsa` | The DSA book, a flip-book site. **It is the challenge's repo and changes every day.** Never make another repo for solutions |
| `../projects/workflows` | Content Studio. Only video editing and its templates. No solutions or challenge notes there |

Read `../projects/dsa/README.md` before changing the book, and `../projects/workflows/README.md` before making a video.

On GitHub: this folder is `gaurav0973/striver-45` (private), the book is `gaurav0973/dsa-scratchbook` (**public**: check new photos for private details before a push), the studio is `gaurav0973/content-studio` (private).

## Commands
- `python challenge.py status`: run it first in every session, and tell the user what is due.
- `python challenge.py solved <day> "Title" ...`: after the user has solved it. `--help` shows the rest.
- The book: `npm run dev` in `../projects/dsa`, then http://localhost:3000.
- The studio works from here too: `python ../projects/workflows/studio/studio.py open`. Its skills are in `../projects/workflows/.claude/skills/<name>/SKILL.md`; read `studio/SKILL.md` there first. Paths in those skills start at `../projects/workflows/`.

## Rules
- **The user writes every solution.** Copied solutions mean disqualification. Explain ideas, ask questions, review their code and find bugs, but never write code they will submit.
- `solved` is for problems the user really solved on takeUforward. Never mark one early.
- Statements in `info.json` are in our own words, not copied. Leave `mistakes` and `patterns` for what the user says.
- Never post, submit, commit or push unless the user asks.
- For videos: `S day <job> "Commit45 Day 5"` before `S start`, so each day has one folder in `../projects/workflows/projects/`. Templates are made on that repo's `new-template` branch.

## Points and dates
- 20 points when solved on the unlock day (from 00:00 IST), 15 later. Ties: more valid referrals, then earlier registration. The top 500 get a T-shirt.
- Both posts are public, carry `#Commit45WithTUF`, and are needed for any reward.

| Date | What |
|---|---|
| Before 1 January | Register |
| 1 January | Start post (late joiners: before 5 January) |
| 10 January | Last day friends can join with the user's link. Each must solve 8 problems |
| 14 February | Last day. Finish post when all is done |
| 15 to 17 February | Submit both links on the challenge page |
| 1 March | Winners |

Striver wants people who do it "for the love of the game": posts show honest work, including what went wrong.
