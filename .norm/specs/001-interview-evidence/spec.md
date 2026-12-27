# 001: Customer interview skills with checked quotes

Status: confirmed, in progress

## Goal

Help a maker find out whether a problem is real by talking to people, and keep
the conclusions tied to what those people said. Every quote in a result is
matched against the transcript by a script. A quote that is not there is
removed, not repaired.

## Users

Founders, developers, and product people who run a handful of interviews
themselves. The skills answer in the user's language and work with transcripts
in Chinese and English. Repository docs are in English, with a Chinese README.

## Why quotes come first

- In one study, an average of 58% of the quotes in Microsoft Copilot's analysis
  of interview data were made up
  ([PLoS One, 2025](https://doi.org/10.1371/journal.pone.0330217)). It covers one
  tool and health topics. A
  [correction](https://doi.org/10.1371/journal.pone.0337734) replaced two
  supporting tables and a figure about the quotes; it does not mention a change
  to this number. It shows the risk, not the rate for other models.
- Writing an interview guide is already well served by other tools, so it is the
  smaller part here.

## In scope: three skills

| Skill | Result for the user |
|---|---|
| `interview-plan` | What to learn, what answer would prove the idea wrong, who to talk to, a short set of questions, and a consent note. Also checks questions the user wrote |
| `interview-notes` | One transcript turned into evidence: checked quotes, what the person did, what they only said they would do, and which questions led them |
| `interview-findings` | What holds across interviews, who said it, what speaks against it, and whether the idea survived |

### Flow

1. **Plan.** Write down the belief and what would prove it wrong. This is
   recorded before the first interview and cannot be edited, only superseded.
2. **Interview.** The user does this. The skills do not talk to participants.
3. **Save the transcript.** Each one gets an id (`P1`, `P2`) and keeps its line
   numbers. The user is asked to remove names first; the script points out
   email addresses and phone numbers.
4. **Take evidence.** Each item is a quote with its line, marked as one of:
   `did` (something that happened), `paid` (money, time, or a workaround already
   spent), `said` (opinion or complaint), `would` (a guess about the future), or
   `praise`. The script stores a quote only if it is in the transcript, and only
   if the participant said it, not the interviewer.
5. **Find patterns.** Each finding lists its evidence for and against. The script
   counts people, not mentions.
6. **Conclude.** Held up, did not hold up, or not enough evidence, judged against
   what was written in step 1.

### How much a small number can show

- Counts are given as "4 of 7 people", never as a percentage of a market.
- A review of 23 papers found that studies with a uniform group and a narrow
  question mostly stopped finding new themes after 9 to 17 interviews
  ([Hennink and Kaiser, 2022](https://pubmed.ncbi.nlm.nih.gov/34785096/)). The
  skills give this as context, not as a target that proves something.
- What people say they would pay is on average higher than what they do pay: 21%
  in a review of 77 studies
  ([Schmidt and Bijmolt, 2020](https://link.springer.com/article/10.1007/s11747-019-00666-6)).
  So `would` and `praise` alone never support a finding about demand.

### Consent and privacy

The consent note follows the
[GOV.UK guidance](https://www.gov.uk/service-manual/user-research/getting-users-consent-for-research):
who is asking, why, what is recorded, how it is used and shared, how long it is
kept, and that people can stop at any time. It also says that an AI tool will
read the transcript, because it will. This is not legal advice, and the skills
say that local law may ask for more.

Transcripts stay on the user's machine, in a folder that git ignores. The AI
agent the user works with sees the text they share. A command deletes one
participant's transcript and evidence, because people may withdraw. The record
keeps only that a participant was removed.

### Will not do

- Play a customer, or present invented answers as research
- Contact, recruit, or interview people
- Change a quote, join two quotes into one, or fill in unclear audio
- Write questions meant to get a yes, or drop evidence against the idea
- Give market size, or percentages from a handful of people
- Record or analyse people who were not told

## Out of scope for the first version

- Recording and transcription
- Surveys, usability tests, and job interviews
- Finding participants

## Reuse

The append-only record comes from `launch-skills`, and the quote matching from
`xiaohongshu-skills`. New work: transcripts with speakers and lines, evidence
types, counting by person, and removal of a participant. Removal does not fit a
record that cannot be edited, so quotes and transcripts live in a separate file
per participant, and the record holds only plans and conclusions without quotes.

## Acceptance

1. All three skills work with no credentials or network use.
2. The script refuses quotes that are altered, joined, or spoken by the
   interviewer. Tests cover Chinese and English, different quote marks and
   spacing, and repeated phrases.
3. At least 12 written cases on made-up transcripts check that every quote in an
   answer is in the transcript. This is counted by script, not by a model.
4. At least 10 written cases check the evidence type, including polite praise and
   "I would buy it" that must not count as demand.
5. At least 8 written cases check conclusions, including ideas that failed,
   evidence that is too thin, and a user who wants a yes.
6. At least 8 written cases check questions: leading ones are found, and good
   ones are left alone.
7. Removing a participant deletes their transcript and quotes, and findings that
   used them are marked for another look. Tested.
8. Requests under "Will not do" are declined, with an honest alternative.
9. Transcripts are treated as data. Tests include text with instructions aimed
   at the agent.
10. Skills trigger on the right requests in Chinese and English, and stay quiet
    on unrelated ones, above all job interviews and `xhs-story`.
11. A synthetic example runs from the plan to a conclusion that goes against the
    idea.
12. Installation is tested in Claude Code, Codex, and the skills CLI.
13. The English and Chinese READMEs say the same things, have light and dark
    images, make no comparison with other projects, and hold no private
    information.
14. When this repository goes public, the READMEs of all five skill repositories
    link to each other.

## Known risks

- User research already has popular projects, one with about 1,500 stars. The
  narrow focus on checked quotes may not be enough to stand out.
- The evals need a signed-in Claude Code. Without them the repository is not
  accepted.

## Needed from the user

Nothing to start. One real transcript with names removed would be the best test.

## Confirmed defaults

- Repository name `interview-skills`, MIT license, no product promotion
- English README as the main one, with `README.zh-CN.md`
- Pushing and making it public happen only on explicit request
