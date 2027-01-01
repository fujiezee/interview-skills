# Customer interview skills for Claude Code and Codex

English | [简体中文](README.zh-CN.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/hero-dark.svg">
  <img src="assets/readme/hero-light.svg" alt="In made-up interviews, what someone did is kept apart from what they say they would do, a quote that is not in the transcript is refused, and the idea fails because 2 of 5 people did it.">
</picture>

**interview-skills** helps you ask customers without leading them, take exact
quotes from interviews and feedback, and find out whether your idea holds up.

```text
/plugin marketplace add fujiezee/interview-skills
/plugin install interview-skills@interview-skills
```

Then ask: *"Help me plan customer interviews for my idea"*, or *"Analyse this
interview"* with a transcript.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/loop-dark.png">
  <img src="assets/loop-light.png" alt="Set what would prove you wrong, talk to real people, check every quote, and count people.">
</picture>

Try it on made-up interviews: `python3 examples/demo.py`.

## Skills

| Skill | Ask it to |
|---|---|
| `interview-plan` | Set what would prove you wrong, write questions, and check the ones you have |
| `interview-recruit` | Decide who fits, write a personal invitation for you to send, and keep a list that respects a no |
| `interview-notes` | Turn one transcript into exact quotes, sorted by what people did and what they only said |
| `interview-findings` | Count people across interviews and judge whether the idea held up |
| `interview-feedback` | Sort GitHub issues, reviews, or support messages into themes, counted by people |
| `interview-opinions` | Find out what people really say about a product, from posts you collected |

## How quotes are checked

AI tools can invent quotes. Here a script compares each one with the transcript
before it is saved. It refuses a quote when a word was changed, when two
passages were joined, or when someone other than the participant said it. In
written feedback, a passage quoted from another message does not count either.
Differences in spacing, capitals, and quote marks are ignored, and the original
text is what gets saved. In written messages, a single word must be a whole
clause, so that "good" cannot be cut out of "not good".

The script cannot tell whether a quote was picked fairly. It returns the whole
answer around each quote, so that you can look.

## What it will not do

Play your customers. Improve a quote. Send messages or collect addresses. Turn 4
of 5 people into 80% of a market. Leave out the ones who said no.

## Other ways to install

Codex:

```bash
codex plugin marketplace add fujiezee/interview-skills
codex plugin add interview-skills@interview-skills
```

Any agent that reads `SKILL.md`, all skills or one:

```bash
npx skills add fujiezee/interview-skills
npx skills add fujiezee/interview-skills --skill interview-notes
```

The tool needs Python 3.9 or later and no packages. It never connects to the
network.

## Privacy

Transcripts and quotes stay in `~/.interview-skills` (or
`$INTERVIEW_SKILLS_HOME`). The AI agent you use also reads the text you share,
so tell participants; `interview-plan` drafts a consent note that says so. It is
not legal advice.

If someone withdraws, `remove` deletes their transcript and quotes and marks the
findings that used them. It cannot delete your original file or other copies.

When someone turns down an invitation, their name is deleted. A fingerprint stays,
so that the same name cannot be added again. In written feedback, authors are kept
as `A1`, `A2`, and email addresses are removed; names inside a message are not.

## What it knows, and what it does not

- Transcripts need a name in front of each speaker's lines. It does not
  transcribe audio.
- `interview-opinions` does not collect posts. It tells apart people who used the
  product, kind words, and sellers, but that sorting is the agent's judgement.
- Written feedback comes as CSV or JSON. Without a column for the author, it can
  count messages but not people. Someone who writes in two places counts twice.
- The advice on finding people is our own, not a published standard.
- A handful of interviews shows what those people did. It does not show how
  common it is.
- It is new. The tool is tested, but the [cases](evals) that check how an agent
  follows the skills use made-up interviews: 91 of 92 passed. It has not been
  used on real interviews.

## More skills

- [launch-skills](https://github.com/fujiezee/launch-skills): decide whether a
  product is ready for Show HN or Product Hunt, prepare, and read the result.
- [x-skills](https://github.com/fujiezee/x-skills): predict each X (Twitter)
  post, check the real numbers, and keep what works for your account.
- [reddit-skills](https://github.com/fujiezee/reddit-skills): check a
  community's rules before you post on Reddit, and learn from what gets removed.
- [xiaohongshu-skills](https://github.com/fujiezee/xiaohongshu-skills): turn real
  experience into Xiaohongshu (RedNote) notes, and learn from your own numbers.
- [appstore-skills](https://github.com/fujiezee/appstore-skills): check an app
  against Apple's review guidelines, and answer a rejection with checked quotes.
- [animated-github-readme](https://github.com/fujiezee/animated-github-readme): turn
  a real run of your project into an animated README image, and help people find it.

## Development

```bash
python3 tools/sync.py                    # after editing shared/
python3 -m unittest discover -s tests
python3 evals/run.py notes               # also: triggers, findings, feedback, opinions, questions, safety; uses your Claude account
python3 tools/render_images.py           # redraw the images, needs Chrome
```

MIT license.
