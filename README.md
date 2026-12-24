# 15 Claude Skills for Marketing Workflows

Full guide: [15 Claude Skills for Marketing Workflows](https://adlume.co/blog/claude-skills-marketing-workflows/) on the AdLume blog.

Free. Open source. MIT licensed.

Fifteen Claude Skills for the marketing work that stalls just short of done: the
article that needs refreshing, the landing page that never got a second pass,
the newsletter nobody clicks, the brief the freelancer keeps asking questions
about.

## The problem these solve

AI gets you a first draft in thirty seconds. Then the work starts.

You still have to check the angle, fix the CTA, add the proof, cut the filler,
answer the objection and decide whether it is good enough to publish. That is
where most AI-assisted marketing work dies, and it does not die at the blank
page. It dies in the gap between "there is a draft" and "this is finished".
Call it the last twenty percent, which is a figure of speech and not a
measurement, because nobody has measured it.

A prompt like "improve this landing page" cannot close that gap, because it
never says what finished means.

## What makes these skills different

Every skill here carries the same three things, and they are the point:

1. **Review criteria.** What done means for this artifact, written down before
   any rewriting starts. A list a stranger could check, not a feeling.
2. **A verification pass.** A separate read against those criteria that names
   what still fails, run after the writing pass rather than during it.
3. **A stop condition.** The explicit sentence that ends the work, so the model
   neither stops at the first plausible draft nor polishes forever.

Without a stop condition you get one pass. With one you get work that keeps
going until it meets a standard you set.

## The 15 skills

| # | Skill | What you give it |
|---|---|---|
| 1 | SEO Article Refresh | a published article |
| 2 | Landing Page Rewrite | a URL or the pasted copy |
| 3 | Lead Magnet Polish | a draft asset |
| 4 | LinkedIn Asset Post | the asset you want to promote |
| 5 | Ad Angle Generator | your offer |
| 6 | Offer Sharpener | the offer that is not landing |
| 7 | Resource to Demo Email | the resource and the next step |
| 8 | Competitor Message Map | pasted copy from five or so competitors |
| 9 | Experiment Decision Memo | a finished test |
| 10 | Weekly Report Decisions | this week's numbers |
| 11 | Paid Ads Readout | pasted campaign numbers |
| 12 | Recording to Assets | a recording and its transcript |
| 13 | Customer Words to Copy | calls, reviews, tickets |
| 14 | Newsletter Issue Rewrite | a draft issue |
| 15 | Creative Brief Writer | a rough idea for a marketing or creative deliverable |

Every one of them works from something you already have, and none of them log
into an account. Most run on a single artifact you can paste in a minute. Two
are heavier by nature: Customer Words to Copy wants a real corpus of calls,
reviews or tickets, and Competitor Message Map wants several competitors' copy
pasted in. Both are worth the gathering, and neither is a one-minute job.

## Install

### Claude Code

```bash
git clone https://github.com/mardab96/marketing-workflows-claude-skills.git
mkdir -p ~/.claude/skills
cp -r marketing-workflows-claude-skills/*-* ~/.claude/skills/
```

Start a new Claude Code session. Skills activate on their own when what you are
doing matches the description, or you can name one directly.

Each skill folder is self-contained. Nothing in a `SKILL.md` points at another
file in this repo, so copying one folder on its own works exactly as well as
copying all fifteen.

### Anywhere else Claude reads files

The skills are plain Markdown with YAML frontmatter. Paste the `SKILL.md` you
want into the conversation.

## How to use them

Give the skill the artifact and the context it asks for, then let it run to its
stop condition rather than accepting the first version it shows you. The value
is in the second and third pass.

Two habits that change the output more than anything else:

- **Say what you already know is wrong.** "The hero is fine, the proof section
  is the problem" saves an entire pass.
- **Answer the missing-data questions instead of ignoring them.** Every skill
  marks what it could not verify. Those marks are the honest part.

## What they will not do

They do not publish, send, post or spend anything. They do not log into your
accounts. They do not invent quotes, statistics or results your inputs do not
support, and where they cannot verify a claim they mark it rather than smooth
it over.

Anything that leaves your machine is your decision, made after you have read
the draft.

## Repo contents

- `*-*/SKILL.md`: the fifteen skills
- `examples/`: worked samples, input and result, on invented companies
- `scripts/`: the validator and the example checker, plus `claim_scan.py`, a companion you run on a
  draft yourself to list every number, link and hedge in it. It skips front matter
  and fenced code and says which lines. The skills cannot
  call it, because each skill folder travels alone. That is a deliberate trade:
  portability over a shared toolchain.
- `references/`: the output standard and the design principles behind the pack
- `playbooks/`: combinations that work well together

## What this pack does not do

Independent reviewers read this before it shipped and named three gaps twice
each. They are real, they are choices rather than oversights, and you should
know about them before you build a week around this.

**It does not know your voice.** Fifteen skills produce copy for four surfaces
and none of them takes your existing writing as an input. There is no criterion
anywhere that says "this reads like the same person who wrote the last one". If
you are the only writer on your channel, that check is still yours.

**It does not help you choose.** Every skill finishes one thing well and none of
them tells you which of your forty assets to touch first. The playbooks suggest
sorting by the gap between impressions and clicks; nothing here does the sorting.

**It does not remember.** Each skill folder travels alone, which is why copying
one works as well as copying all fifteen, and the cost is that nothing carries
over between runs. The proof you hold, the claims legal will not let you make,
the customer language you extracted last month: you supply all of it again every
time. That trade is deliberate and this is the side of it you pay for.

## Licence

MIT. Use them, change them, ship them inside your own work.

Built by [Marek Dabrowski](https://adlume.co).
