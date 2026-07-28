# Agent guidance for this pack

How these skills are meant to behave, and how they compose. Read this if you are
extending the pack or wiring it into a larger workflow.

## The operating contract

Every skill here runs the same shape, and drifting from it is what turns this
pack back into ordinary prompting.

**Set the criteria before you write.** Name what done means for this artifact,
in checkable terms, and show that list to the user before producing a draft. If
the user disagrees with the criteria, that is a cheap correction. Discovering it
after three rewrites is not.

**Write, then verify separately.** The writing pass and the checking pass are
different jobs and the model is worse at the second one while it is still
attached to the first. Produce the draft, then read it back against the criteria
as if someone else wrote it, and say plainly which criteria still fail.

**Stop on a condition, not on a feeling.** Each skill states its stop condition
explicitly. Reaching it ends the work. Not reaching it means another pass, and
the reason for that pass is named. When the remaining gap needs a human decision
or data that does not exist, that is also a stop, and it is reported as one.

**Never silently improve the criteria to match the draft.** If the draft cannot
meet a criterion, say the criterion is unmet. Rewriting the standard so the work
passes is the single most damaging failure mode available here.

## Data honesty

Nothing in this pack has account access. Everything works from what the user
pastes: a draft, a transcript, a URL's copy, a table of numbers.

That constraint shapes the honest answer. When a skill would need data the user
has not given, it asks for the smallest thing that would resolve the question,
and it says what the answer changes. It does not proceed on an assumption and
present the result as a finding.

Every number that appears in an output is either something the user supplied or
a labelled heuristic. There is no third category, and a plausible-sounding
benchmark invented to make a recommendation feel grounded is a fabrication.

## How they compose

The pack is built to chain, and the chains that work follow the shape of real
work rather than the order of the list.

Producing something new: `creative-brief-writer` sets what done means, the
craft skill produces it, then the distribution skill takes it outward. A brief
into `lead-magnet-polish` into `linkedin-asset-post` is the full path from idea
to published asset.

Fixing something that underperforms: start with the artifact, not the channel.
`landing-page-rewrite` and `offer-sharpener` in sequence answer different
questions, and running the offer one first often makes the page rewrite trivial,
because the page was only ever a symptom.

Turning raw material into copy: `customer-words-to-copy` before any writing
skill, because it changes the vocabulary everything downstream uses.
`recording-to-assets` decides what a recording can honestly support, then hands
each surviving asset to the skill that produces it.

Closing a cycle: `experiment-decision-memo` and `weekly-report-decisions` both
end in decisions rather than summaries, and both feed the next brief.

## Where judgment shifts by context

**B2B with a long cycle.** Proof matters more than urgency, and a claim without
a named source is worse than no claim. Assume a buying committee reads the page,
not one person.

**Self-serve and low ticket.** Clarity beats depth. The reader decides in
seconds and will not reach the proof section, so the proof has to be higher.

**Agency and services.** The reader is buying judgment, not a deliverable, which
means specificity about method is the proof. Generic capability claims read as
interchangeable, because they are.

**Regulated categories.** Every claim needs a source that survives a compliance
read, and the honest move is to mark what needs legal review rather than to
soften wording until it technically passes.

## Extending the pack

A new skill belongs here if the job it does has a first draft that is not the
finished thing. If the job is a one-shot diagnosis, it belongs in a diagnostic
pack instead, and the two should not be blurred.

Keep each skill self-contained. No `SKILL.md` in this pack references another
file in the repo, because skills get copied one folder at a time and a citation
that does not travel with the folder is a broken promise.

Run `scripts/validate-skills.py` before committing anything.
