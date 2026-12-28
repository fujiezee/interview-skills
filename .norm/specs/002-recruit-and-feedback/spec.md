# 002: Inviting people and sorting written feedback

Status: confirmed, in progress

## Goal

Add what comes before an interview (finding people) and what makers already have
without one (issues, reviews, support messages).

## In scope

- `interview-recruit`: who fits, where to look, screening questions, one personal
  invitation at a time, and a local list. One reminder at most. A no deletes the
  name and blocks it by a salted fingerprint.
- `interview-feedback`: import from CSV or JSON, themes with checked quotes,
  counted by authors. Quoted replies and hidden template text are not the
  author's words. Messages without an author are never counted as people.
- Written feedback is stored apart from interviews, so the counts do not mix.

## Out of scope

Sending messages, collecting addresses, network access in the script, matching
one person across sources, sentiment scores, and priorities.

## Known limits

- Similar feedback tools exist, and at least one also counts by customer. The
  difference here is that quotes are matched by a script.
- GOV.UK guidance on finding participants could not be read, so the advice is
  marked as our own.
