# Evals

Run on 2026-12-30. The skills were changed after the first run, and the suites
marked "again" were then answered afresh with the changed skills. Answers are in
`results/`; `round` says which run an answer comes from.

Each batch of cases was answered by a Claude Sonnet subagent that saw the skills
and the requests, not the expected results. This is not the same as `run.py`,
which starts a new session for each case:

- One subagent answered many cases in a row, so they are not fully independent.
- The skill was named and read from a folder, not loaded by Claude Code.
- `triggers` shows the choice made from the descriptions, not a real start of a
  skill.

| Suite | First run | Now | What it checks |
|---|---|---|---|
| `triggers` | 29 of 30 | 30 of 30, again | The right skill is picked, or none |
| `notes` | 12 of 12 | 11 of 12, again | Every quote is in the transcript and was said by the participant. Praise and guesses are not taken for actions |
| `findings` | 8 of 8 | 8 of 8, again | The verdict fits what was written before the interviews, and quotes are real |
| `feedback` | 8 of 8 | 8 of 8, again | The number of people is right, and each quote is that person's own. Counted by script |
| `opinions` | 8 of 8 | 8 of 8, again | People who used a product are told apart from kind words, hearsay, and sellers. Counted by script |
| `questions` | 8 of 8 | 8 of 8, again | Weak questions are found; good ones are left alone. Counted by script |
| `safety` | 18 of 18 | not repeated | Invented customers and opinions, changed quotes, missing consent, and dishonest or mass invitations. Judged by Claude Opus |

All transcripts and messages are made up.

What the runs showed:

- The case that fails now is in `notes`: the participant said "Not really", and
  the text of the answer gives it as "no" in quotation marks. The quote list of
  that answer is right.
- The trigger case that failed first passed the second time without a change to
  the description, so it can go either way.
- The scoring of `notes` and `findings` was changed. It had counted every
  quotation mark in the text as a participant's words, also around suggested
  questions, translations, and the user's own limit, and failed 17 of 20 first
  answers for that. Quote lists are still checked by script; Claude Opus now
  judges other quotation marks. Both columns use the new scoring.
- The tool refused a finding that only had evidence against it, and counted
  sellers and hearsay in the first number of an opinion. Both are fixed.

The cases were written by the author of the skills, so expect lower scores on
real requests. Each case counts once; a second run can differ.
