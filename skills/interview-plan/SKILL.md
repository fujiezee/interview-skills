---
name: interview-plan
description: "Prepare customer or user interviews that test an idea: what would prove it wrong, who to talk to, a short question list, and a consent note. Also checks interview questions for leading or hypothetical wording. Use for \"help me plan customer interviews\", \"what should I ask users about my idea\", \"are these interview questions leading\", \"I'm talking to three customers tomorrow\", \"帮我设计用户访谈\", \"访谈提纲\", \"这些访谈问题有没有诱导性\", \"怎么验证用户需求\". Not for finding or inviting people (interview-recruit), job interviews, surveys, journalism, or being interviewed for a Xiaohongshu note (xhs-story)."
---

# Interview Plan

Read `references/ground-rules.md` and `references/asking.md`.

`interviewbook.py` below is this skill's own `scripts/interviewbook.py`. It uses
only Python's standard library and never connects to the network.

## A new plan

1. **Write down the belief** as something that can be wrong: who has which
   problem, how often, and what it costs them. If they give you a product
   instead ("people need my app"), ask what problem it solves and for whom.
2. **Ask what would prove it wrong**, before any question list. Suggest a clear
   line, such as "fewer than 3 of 8 did anything about it in the last month".
   The user decides. After they agree, record it:
   `interviewbook.py plan --belief "..." --wrong-if "..." --who "..."`.
   It cannot be edited, only replaced with `--supersedes`.
3. **Who to talk to:** two or three things that can be checked, such as "sent an
   invoice in the last two weeks", and who to leave out.
4. **Questions:** five to seven, in the order of a conversation, starting with
   the last time it happened. Add one or two follow-ups for each. Do not mention
   the idea. For each question, say in a few words what it tests.
5. **Consent note:** a draft with gaps for what you do not know.

Ask only for what you need; with enough to go on, deliver the plan.

## Checking questions they wrote

Go through them by number. For each problem, quote the words, name it, and give
a better question. Leave good ones alone and say that they are good. Do not find
fault to seem thorough.

If an interview is the wrong tool, for example to learn how many people have a
problem, say so and name a better one.
