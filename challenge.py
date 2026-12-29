"""Commit45 from one place. Problems live in the DSA book; this file only adds them there and counts.

  python challenge.py status                                  where I am today
  python challenge.py solved 5 "Two Sum" --topic Arrays --difficulty Easy --leetcode URL --striver URL
  python challenge.py note 5 "binary search finally clicked"   the line on that day's page
  python challenge.py links 5 --x URL --youtube URL --short URL   that day's posts, shown in README.md
  python challenge.py video 5 --long FILE --short FILE --thumbnails A.png B.png   copies into editedVideo/Day-5
  python challenge.py readme                                  write the day table in README.md again
  python challenge.py posted start URL                        or: posted finish URL
  python challenge.py submitted                               both links are on takeUforward
"""
import argparse
import json
import re
import shutil
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
BOOK = HERE.parent / "projects/dsa"
PROBLEMS = BOOK / "public/problems"
DAY_LINES = BOOK / "days.json"
PROGRESS = HERE / "progress.json"
README = HERE / "README.md"
EDITED = HERE / "editedVideo"   # never committed
SITE = "https://dsa45withtuf.mauryai.in"
TABLE_START, TABLE_END = "<!-- days:start -->", "<!-- days:end -->"
POSTS = {"x": ("X", ("x.com", "twitter.com")), "youtube": ("Video", ("youtube.com", "youtu.be")), "short": ("Short", ("youtube.com", "youtu.be"))}
DETAILS = """# Day {day}: details for posting

## Long video
Titles to test:
- A:
- B:

Description:

Tags:

## Short
Title:

Description:

## X post

## Thumbnail test
Which one won, and by how much:
"""
START, DAYS, PER_DAY = date(2027, 1, 1), 45, 4
TOPICS = ["Basics", "Sorting", "Arrays", "Binary Search", "Strings", "Linked List", "Recursion", "Bit Manipulation", "Stack & Queue",
          "Sliding Window & Two Pointers", "Heaps", "Greedy", "Binary Trees", "BST", "Graphs", "Dynamic Programming", "Tries"]


def read(file, empty):
    return json.loads(file.read_text(encoding="utf-8")) if file.exists() else empty


def write(file, data):
    file.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def unlocks(day):
    return START + timedelta(days=day - 1)


def solved_problems():
    """Challenge problems in the book, by day."""
    found = [(read(file, {}), file.parent) for file in PROBLEMS.glob("[!_]*/info.json")]
    return sorted(((info["commit45"], info["title"], folder) for info, folder in found if info.get("commit45")), key=lambda p: (p[0]["day"], p[1]))


def on_time(mark):
    return date.fromisoformat(mark["solved"]) <= unlocks(mark["day"])


def status(today):
    problems, progress = solved_problems(), read(PROGRESS, {})
    points = sum(20 if on_time(mark) else 15 for mark, _, _ in problems)
    day = (today - START).days + 1
    print(f"Starts in {1 - day} days." if day < 1 else f"Day {day} of {DAYS}." if day <= DAYS else "The 45 days are over.")
    print(f"Solved {len(problems)} of {DAYS * PER_DAY}, {points} points by my own count.")
    for number in range(1, min(day, DAYS) + 1):
        left = PER_DAY - sum(mark["day"] == number for mark, _, _ in problems)
        if left > 0:
            print(f"  day {number}: {left} left" + ("  <- today, 20 points each until midnight" if number == day else "  (15 points each)"))
    for mark, title, folder in problems:
        missing = [name for name in ("notes", "solution") if not any(folder.glob(f"{name}*"))]
        if missing:
            print(f"  {title} (day {mark['day']}) has no {' or '.join(missing)} yet")
    if not progress.get("start") and day >= 1:
        print("! START POST is missing. Late joiners must post before 5 January. No post, no reward.")
    if day <= 10:
        print("- Friends must join with my link by 10 January and solve 8 problems each.")
    if day >= DAYS and not progress.get("finish"):
        print("! FINISH POST is missing.")
    if date(2027, 2, 15) <= today <= date(2027, 2, 17) and not progress.get("submitted"):
        print("! SUBMIT BOTH LINKS on takeuforward.org/commit-45 by 17 February.")


def write_readme():
    """Writes the table of days in README.md. Only days with a solved problem or a post are in it."""
    days = {int(day): posts for day, posts in read(PROGRESS, {}).get("days", {}).items()}
    problems = {}
    for mark, title, folder in solved_problems():
        problems.setdefault(mark["day"], []).append(f"[{title}]({SITE}/problems/{folder.name})")
    rows = []
    for day in sorted(days.keys() | problems.keys()):
        posts = days.get(day, {})
        x = f"[Post]({posts['x']})" if "x" in posts else "–"
        youtube = " · ".join(f"[{POSTS[name][0]}]({posts[name]})" for name in ("youtube", "short") if name in posts) or "–"
        rows.append(f"| [Day {day}]({SITE}/#day-{day}) | {'<br>'.join(problems.get(day, [])) or '–'} | {x} | {youtube} |")
    table = "\n".join(["| Day | Problems | X | YouTube |", "|---|---|---|---|", *rows]) if rows else "Day 1 is on 1 January 2027."
    text = README.read_text(encoding="utf-8")
    if text.count(TABLE_START) != 1 or text.count(TABLE_END) != 1:
        sys.exit(f"README.md needs the lines {TABLE_START} and {TABLE_END} once each. The table was not written.")
    before, rest = text.split(TABLE_START)
    README.write_text(f"{before}{TABLE_START}\n{table}\n{TABLE_END}{rest.split(TABLE_END)[1]}", encoding="utf-8", newline="\n")


def links(args):
    given = {name: getattr(args, name) for name in POSTS if getattr(args, name)}
    if not given:
        sys.exit("Give at least one link: --x, --youtube or --short.")
    for name, url in given.items():
        parts, hosts = urlparse(url), POSTS[name][1]
        host = (parts.hostname or "").removeprefix("www.").removeprefix("m.")
        if parts.scheme != "https" or host not in hosts or re.search(r"[\s()|<>]", url):
            sys.exit(f"--{name} needs an https link from {' or '.join(hosts)}.")
    progress = read(PROGRESS, {})
    progress.setdefault("days", {}).setdefault(str(args.day), {}).update(given)
    write(PROGRESS, progress)
    write_readme()
    print(f"Day {args.day} is updated in README.md.")


def video(args):
    """Copies the finished files of a day into its folder, under fixed names. The studio's files stay where they are."""
    folder = EDITED / f"Day-{args.day}"
    copies = [(source, folder / name) for source, name in ((args.long, "long-form.mp4"), (args.short, "shortform.mp4")) if source]
    copies += [(source, folder / "thumbnails" / f"{letter}{source.suffix.lower()}") for letter, source in zip("ABCDEFGH", args.thumbnails)]
    for source, target in copies:
        if not source.is_file():
            sys.exit(f"There is no file {source}. Nothing was copied.")
        if target.suffix == ".mp4" and source.suffix.lower() != ".mp4":
            sys.exit(f"{source.name} is not an mp4. Nothing was copied.")
        if target.exists() and not args.replace:
            sys.exit(f"{target} is already there. Nothing was copied. Add --replace to use the new one.")
    (folder / "thumbnails").mkdir(parents=True, exist_ok=True)
    for source, target in copies:
        shutil.copy2(source, target)
    details = folder / "details.md"
    if not details.exists():
        details.write_text(DETAILS.format(day=args.day), encoding="utf-8")
    print(f"{folder}")
    for name in ("long-form.mp4", "shortform.mp4"):
        print(f"  {name}: {'ready' if (folder / name).exists() else 'missing'}")
    print(f"  thumbnails: {len(list((folder / 'thumbnails').iterdir()))}\n  details.md: titles, description, tags and post text go here")


def solved(args, today):
    if not 1 <= args.day <= DAYS:
        sys.exit(f"The day must be 1 to {DAYS}.")
    if today < unlocks(args.day):
        sys.exit(f"Day {args.day} unlocks on {unlocks(args.day)}.")
    slug = re.sub(r"[^a-z0-9]+", "-", args.title.lower()).strip("-")
    file = PROBLEMS / slug / "info.json"
    info = read(file, None)
    if info and info.get("commit45"):
        sys.exit(f"{info['title']} is already in the book, on day {info['commit45']['day']}.")
    if not info:
        if not args.topic or not args.difficulty:
            sys.exit("A new problem needs --topic and --difficulty.")
        links = {name: url for name, url in (("leetcode", args.leetcode), ("striver", args.striver)) if url}
        info = {"title": args.title, "topic": args.topic, "difficulty": args.difficulty, "date": today.isoformat(),
                "statement": "", "examples": [], "constraints": [], "complexity": {}, "patterns": [], "mistakes": [], "links": links, "related": []}
    info["commit45"] = {"day": args.day, "solved": today.isoformat()}
    file.parent.mkdir(parents=True, exist_ok=True)
    write(file, info)
    write_readme()
    print(f"In the book: {file.parent}\nNow add notes.jpg and solution-1.jpg there, and fill in info.json.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--today", type=date.fromisoformat, default=date.today(), help="pretend it is this date, such as 2027-01-05")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("status")
    line = commands.add_parser("note")
    line.add_argument("day", type=int, choices=range(1, DAYS + 1), metavar="day")
    line.add_argument("text")
    one = commands.add_parser("solved")
    one.add_argument("day", type=int)
    one.add_argument("title")
    one.add_argument("--topic", choices=TOPICS)
    one.add_argument("--difficulty", choices=["Easy", "Medium", "Hard"])
    one.add_argument("--leetcode")
    one.add_argument("--striver")
    day_links = commands.add_parser("links")
    day_links.add_argument("day", type=int, choices=range(1, DAYS + 1), metavar="day")
    for name in POSTS:
        day_links.add_argument(f"--{name}", metavar="URL")
    files = commands.add_parser("video")
    files.add_argument("day", type=int, choices=range(1, DAYS + 1), metavar="day")
    files.add_argument("--long", type=Path, metavar="FILE")
    files.add_argument("--short", type=Path, metavar="FILE")
    files.add_argument("--thumbnails", type=Path, nargs="+", default=[], metavar="FILE")
    files.add_argument("--replace", action="store_true", help="use the new files in place of the ones already there")
    commands.add_parser("readme")
    post = commands.add_parser("posted")
    post.add_argument("which", choices=["start", "finish"])
    post.add_argument("url")
    commands.add_parser("submitted")
    args = parser.parse_args()
    if not PROBLEMS.is_dir():
        sys.exit(f"The DSA book is not at {PROBLEMS}.")
    if args.command == "status":
        status(args.today)
    elif args.command == "solved":
        solved(args, args.today)
    elif args.command == "note":
        write(DAY_LINES, read(DAY_LINES, {}) | {str(args.day): args.text})
        print(f"On the page of day {args.day}.")
    elif args.command == "links":
        links(args)
    elif args.command == "video":
        video(args)
    elif args.command == "readme":
        write_readme()
        print("README.md is up to date.")
    else:
        progress = read(PROGRESS, {})
        progress |= {args.which: args.url} if args.command == "posted" else {"submitted": args.today.isoformat()}
        write(PROGRESS, progress)
        print("Saved.")


if __name__ == "__main__":
    main()
