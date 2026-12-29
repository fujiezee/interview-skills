#!/usr/bin/env python3
"""From the plan to a conclusion that goes against the idea, and a look at public
opinions and written feedback. All interviews and messages are made up.

  python3 examples/demo.py
"""
import contextlib
import io
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "shared" / "scripts"))
import interviewbook  # noqa: E402

BELIEF = "People who live alone throw food away every week"
WRONG_IF = "fewer than 3 of 5 threw food away in the last 7 days"
ANSWERS = (  # what each person said, then the quotes taken from it
    ("Yesterday I threw away half a salad. I would love an app for that.", (("Yesterday I threw away half a salad", "did"), ("I would love an app for that", "would"))),
    ("Nothing last week. I freeze everything.", (("Nothing last week", "did"),)),
    ("I can't remember the last time. Sounds like a great idea, though.", (("I can't remember the last time", "said"), ("Sounds like a great idea", "praise"))),
    ("On Sunday I binned some old bread.", (("On Sunday I binned some old bread", "did"),)),
    ("No waste this week, I eat at work. But I would download it.", (("No waste this week", "did"), ("I would download it", "would"))),
)


def run(*args, stdin=""):
    out, sys.stdin = io.StringIO(), io.StringIO(stdin)
    with contextlib.redirect_stdout(out):
        if interviewbook.main([str(a) for a in args]):
            raise SystemExit("demo failed")
    return json.loads(out.getvalue())


with tempfile.TemporaryDirectory() as folder:
    os.environ["INTERVIEW_SKILLS_HOME"] = folder
    sys.stdout.reconfigure(encoding="utf-8")
    print("MADE-UP INTERVIEWS\n")
    plan = run("plan", "--belief", BELIEF, "--wrong-if", WRONG_IF, "--who", "lives alone, cooks at home")["id"]
    print(f"Plan {plan}   {BELIEF}\nWrong if  {WRONG_IF}\n")
    for said, quotes in ANSWERS:
        pid = run("transcript-add", "-", "--participant", "Guest", "--other", "Q", stdin=f"Q: When did you last throw food away?\nGuest: {said}")["id"]
        for e in run("evidence-add", pid, "-", stdin=json.dumps([{"quote": q, "kind": k} for q, k in quotes]))["saved"]:
            print(f"{e['id']}  {e['kind']:<7} \"{e['quote']}\"")
    bad = run("evidence-add", "P2", "-", stdin=json.dumps([{"quote": "I waste food all the time", "kind": "did"}]))["refused"][0]
    print(f"\nRefused   \"{bad['quote']}\": {bad['reason']}\n")
    f1 = run("finding-add", "--text", "threw food away in the last 7 days", "--for", "P1-E1", "P4-E1", "--against", "P2-E1", "P5-E1")
    f2 = run("finding-add", "--text", "like the idea of an app", "--for", "P1-E2", "P3-E2", "P5-E2")
    for f in (f1, f2):
        print(f"{f['id']}  {f['count']} {f['text']}" + (" (only words)" if f["only_words"] else ""))
    end = run("conclude", plan, "--verdict", "failed", "--reason", "F1 is 2 of 5, below the line. F2 is only words.", "--findings", "F1", "F2", "--approved")
    print(f"\nVerdict   {end['verdict']}: {end['reason']}")

    print("\nMADE-UP OPINIONS ABOUT A TOOL\n")
    posts = [{"who": "ana", "text": "Use it daily, search is solid."}, {"who": "ana", "text": "Got an account warning after two days."},
             {"who": "ben", "text": "Great project!"}, {"who": "cy", "text": "Great project! Try our proxies."}]
    run("feedback-add", "-", "--about", "Tool X", "--source", "forum", "--text", "text", "--author", "who", stdin=json.dumps(posts))
    for text, quotes in (("good", (("R1", "search is solid", "used"), ("R3", "Great project!", "polite"), ("R4", "Great project!", "selling"))),
                         ("account risk", (("R2", "Got an account warning", "used"),))):
        run("theme-add", "-", "--about", "Tool X", "--text", text, stdin=json.dumps([{"item": i, "quote": q, "kind": k} for i, q, k in quotes]))
    for t in run("themes", "--about", "Tool X")["themes"]:
        kinds = ", ".join(f"{n} {k}" for k, n in t["authors_by_kind"].items() if n)
        print(f"{t['id']}  {t['text']}: {kinds}" + "".join(f"; {', '.join(a)} also in {o}" for o, a in t["authors_also_in"].items()))

    print("\nMADE-UP FEEDBACK\n")
    messages = [{"who": "ana", "text": "The export lost my list."}, {"who": "ana", "text": "Export broke again!"}, {"who": "ana", "text": "Still no fix for export?"},
                {"who": "ben", "text": "> The export lost my list.\nSame for me, I typed it all again."}, {"who": "eve", "text": "Please add a dark mode."}]
    run("feedback-add", "-", "--source", "forum", "--text", "text", "--author", "who", stdin=json.dumps(messages))
    quotes = (("R1", "The export lost my list."), ("R2", "Export broke again!"), ("R3", "Still no fix for export?"), ("R4", "I typed it all again"))
    t = run("theme-add", "-", "--text", "export loses data", stdin=json.dumps([{"item": i, "quote": q, "kind": "did"} for i, q in quotes]))["saved"]
    print(f"{t['id']}  {t['text']}: {t['count']}, {t['messages']} messages, {t['most_from_one_author']} of them from one person")
    bad = run("theme-add", "-", "--text", "x", stdin=json.dumps([{"item": "R4", "quote": "The export lost my list.", "kind": "did"}]))["refused"][0]
    print(f"Refused   \"{bad['quote']}\" from {bad['item']}: {bad['reason']}")
