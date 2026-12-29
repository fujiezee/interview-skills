---
name: interview-feedback
description: "Sort written user feedback, such as GitHub issues, app reviews, support messages, or survey comments, into themes counted by people, with exact, checked quotes. Use for \"what do our GitHub issues complain about\", \"analyse these app reviews\", \"group this customer feedback\", \"which request comes from the most users\", \"整理用户反馈\", \"分析这些应用评论\", \"客服消息里大家都在抱怨什么\". Not for interview transcripts (interview-notes, interview-findings), what the public says about a product (interview-opinions), fixing one bug, code review feedback, or replying to customers."
---

# Interview Feedback

Read `references/ground-rules.md` and `references/evidence.md`.

`interviewbook.py` below is this skill's own `scripts/interviewbook.py`. It uses
only Python's standard library and never connects to the network.

1. **Import it.** Look at the columns first, then for example:

   ```bash
   gh issue list --state all --limit 500 --json author,title,body,createdAt,url > issues.json
   interviewbook.py feedback-add issues.json --source github --text title body \
     --author author.login --date createdAt --ref url --skip-author <the user's own login>
   ```

   CSV works the same way with its column names. Text pasted in chat goes into a
   JSON file first, copied exactly. Leave out the user's own messages and bots.
   Email addresses are replaced with `[email]`. If the user does not want
   anything kept, set `INTERVIEW_SKILLS_HOME` to a temporary folder and delete it
   afterwards.
2. **Read all of it** with `interviewbook.py feedback`, page by page with
   `--start` until `next_start` is null. If there is too much, say how much you
   read and how it was chosen.
3. **Name themes by the problem**, not by the feature people ask for. "Loses
   work when offline" is a theme; "add sync" is one person's solution.
4. **Save each theme** with a quote from every message that belongs to it, as a
   JSON list of `{"item": "R3", "quote": "...", "kind": "did"}`:
   `interviewbook.py theme-add <file> --text "..."`. The count comes from these
   quotes, so a message without one is not counted. Look also for messages that
   say the opposite.
5. **Answer** from `interviewbook.py themes`:
   - each theme with its count of authors, and one or two quotes with their ids
   - where one author wrote most of the messages
   - messages without an author, as messages and never as people
   - what is in no theme, in a line or two
   - what this cannot show

People who write are not all users: those who left or are content rarely do. So
the order of themes is not a list of what to build. To learn how bad a problem
is, suggest talking to a few of these people with `interview-plan`.
