---
name: interview-opinions
description: "Find out what people really say about a product, tool, or topic from posts, comments, or reviews the user has collected: who used it, who is only polite, who is selling, with checked quotes and counts of people. Use for \"what do people really think of X\" with posts at hand, \"are these reviews real experiences or ads\", \"summarise these Reddit comments about X\", \"大家到底怎么评价 X\", \"这些评论里有多少人真的用过\", \"帮我看看这些测评靠不靠谱\". Not for feedback sent to the user's own product (interview-feedback), interview transcripts (interview-notes), collecting posts, or summarising one article."
---

# Interview Opinions

Read `references/ground-rules.md` and `references/opinions.md`.

`interviewbook.py` below is this skill's own `scripts/interviewbook.py`. It uses
only Python's standard library and never connects to the network.

1. **Get the posts from the user.** They paste or export them, or use a tool they
   already have. Each needs its text, and if possible an author, a date, and a
   link. Do not log in anywhere or get around a block. Without posts, say that
   there is nothing to judge yet and which two or three places would help. Never
   answer from memory as if you had read posts.
2. **Import them** under the topic. Text from chat goes into a JSON file first,
   copied exactly:

   ```bash
   interviewbook.py feedback-add posts.json --about "X" --source reddit \
     --text text --author author --date date --ref url
   ```

   Use `--about "X"` in every command, so that topics do not mix. Run it once
   per source. Leave out the maker's own posts with `--skip-author`.
3. **Read all of it** with `interviewbook.py feedback --about "X"`, page by page
   until `next_start` is null. If you read only part, say which part and why.
4. **Save each opinion** with one quote per person, as a JSON list of
   `{"item": "R3", "quote": "...", "kind": "used"}`:
   `interviewbook.py theme-add <file> --about "X" --text "..."`.
   Look for the opposite of every opinion. A quote must keep its "not" and its
   "but".
5. **Answer** from `interviewbook.py themes --about "X"`:
   - one or two sentences that answer the question, or say that it stays open
   - each opinion with its number of people who used it, the first number in
     `count`. Name the other kinds
     apart, never in the same number
   - one quote for each, unchanged, with its link and date
   - people who appear on both sides (`authors_also_in`), and equal texts from
     different authors
   - how many posts and people were read, from where, and what was not read

The sorting into kinds is your judgement; the script checks only the words and
the counts. Say so once. Do not turn counts into a score or a percentage, and do
not help to find out who a critic is.
