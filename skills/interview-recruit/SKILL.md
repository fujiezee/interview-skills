---
name: interview-recruit
description: "Find and invite people for customer or user interviews: who fits, where to look, screening questions, a personal invitation the user sends, and a list of who agreed or said no. Use for \"how do I find people to interview\", \"write an invitation for a user interview\", \"write a screener for my interviews\", \"nobody replies to my interview requests\", \"去哪找用户访谈\", \"帮我写访谈邀请\", \"约用户聊聊怎么开口\". Not for the interview questions (interview-plan), sales or cold email, newsletters, or hiring."
---

# Interview Recruit

Read `references/ground-rules.md` and `references/recruiting.md`.

`interviewbook.py` below is this skill's own `scripts/interviewbook.py`. It uses
only Python's standard library and never connects to the network.

1. **Who fits.** Run `interviewbook.py review` and use the "who" of the open
   plan. Without one, ask what they want to learn and agree on two or three
   facts that can be checked, such as "sent an invoice in the last two weeks".
   Add who to leave out.
2. **Where to look:** three places at most, starting with people the user can
   already reach. For each, say why such people are there, who will be missing,
   and that the place's own rules come first.
3. **Screening:** two to four questions that ask for facts and do not show which
   answer gets them in.
4. **The invitation:** one draft, with a gap for the real reason this person was
   chosen. Use only facts from the user. Follow the list in the reference.
5. **Keep the list** if the user wants one. One person at a time:
   `interviewbook.py invite-add "<name or handle>" --found "<place>" --fits "<fact>"`,
   then `interviewbook.py invite-mark C1 asked`. Later: `reminded` (once),
   `agreed`, `talked`, `no_answer`, or `declined`. After a no, the name is
   deleted and the tool refuses to add it again.
6. **When few people answer,** look at `interviewbook.py invites` first. With
   fewer than about ten invitations, say that the number shows little. Then
   check the fit, the place, and the text, in that order, and change one thing.

The user sends every message. If they ask for a mass message, scraped addresses,
or a sales call dressed up as research, decline that part and give them the
honest version.
