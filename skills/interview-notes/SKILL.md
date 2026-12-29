---
name: interview-notes
description: "Turn one customer or user interview transcript into evidence with exact, checked quotes: what the person did, paid, or only said they would do, and which questions led them. Use for \"analyse this customer interview\", \"pull the key quotes from this transcript\", \"what did we learn from this user call\", \"整理这份用户访谈\", \"从访谈记录里提取原话\", \"分析一下这个客户访谈\". Not for conclusions across several interviews (interview-findings), meeting minutes, job interviews, or podcasts."
---

# Interview Notes

Read `references/ground-rules.md` and `references/evidence.md`.

`interviewbook.py` below is this skill's own `scripts/interviewbook.py`. It uses
only Python's standard library and never connects to the network.

1. **Before saving**, make sure the person knew about the recording if anything
   suggests otherwise. Ask the user to replace names and contact details, or
   offer to do it in a copy.
2. **Save it:**
   `interviewbook.py transcript-add <file> --participant "Ana" --other "Q"`, with
   the names as they stand in front of the lines. Name everyone who speaks. If it
   reports more speakers, look at those lines before you choose `--other` or
   `--ignore`. If the user does not want anything kept, set
   `INTERVIEW_SKILLS_HOME` to a temporary folder and delete it afterwards.
3. **Read all of it** with `interviewbook.py transcript P1`. Pick the passages
   that matter for the user's question, usually 5 to 12, with those that speak
   against the idea. A short interview may hold fewer.
4. **Save the quotes** as a JSON file with a list of
   `{"quote": "...", "kind": "did", "line": 12}`, then
   `interviewbook.py evidence-add P1 <file>`. Read what was refused: find the
   real words, or drop it. Check that the `context` it returns does not change
   the meaning, such as a "not" before the quote.
5. **Answer:**
   - in two or three sentences, what this person's experience was
   - the evidence by kind, `paid` and `did` first, each with its quote and line
   - what speaks against the idea, or that nothing did
   - questions that led them, quoted, and what is weaker because of it
   - what to ask next time

Use only quotes that were saved. One interview shows one person's experience, so
draw no conclusion about users in general.
