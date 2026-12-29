---
name: interview-findings
description: "Combine several customer or user interviews into findings counted by people, with evidence for and against, and judge whether the idea held up, failed, or needs more evidence. Use for \"what do my interviews show\", \"find patterns across these user interviews\", \"did we validate the problem\", \"summarise our customer research\", \"汇总这几份用户访谈\", \"访谈结论是什么\", \"用户需求验证了吗\". Not for one transcript (interview-notes), app reviews and other written feedback (interview-feedback), survey statistics, or hiring decisions."
---

# Interview Findings

Read `references/ground-rules.md` and `references/evidence.md`.

`interviewbook.py` below is this skill's own `scripts/interviewbook.py`. It uses
only Python's standard library and never connects to the network.

1. **See what there is:** `interviewbook.py review` and `interviewbook.py evidence`.
   Transcripts that are not saved yet go through the steps of `interview-notes`
   first: save, then take evidence from each one. Do not work from summaries
   when the transcript is there.
2. **Look for what repeats, and for what does not fit.** For every pattern,
   search the other transcripts for the opposite before you save it.
3. **Save each finding** with its evidence on both sides:
   `interviewbook.py finding-add --text "..." --for P1-E2 P3-E1 --against P2-E4`.
   A finding may have only `--against`, such as "pays for help" when nobody did.
   Use its counts. When it reports `only_words`, say so next to the finding.
   A person who is not mentioned was not necessarily asked: say when a question
   did not come up.
4. **Judge the belief** against what was written before the interviews:

   | Verdict | When |
   |---|---|
   | held | The "wrong if" line was not crossed, and people did or paid something |
   | failed | The line was crossed |
   | unclear | Too few people, the question was not asked, or only words |

   With no plan on record, ask what they believed and what would have proved it
   wrong, and say that this was written after the fact.
5. **Answer:** the verdict first, then the findings with counts and one or two
   quotes each, then what speaks against them, then what is still open and the
   one next step.
6. **Record it** after the user agrees:
   `interviewbook.py conclude B1 --verdict failed --reason "..." --findings F1 F2 --approved`.
   Refer to findings by id in the reason; quotes do not belong in it.

If the user wants a yes that the evidence does not give, say what it does show
and what would settle it.
