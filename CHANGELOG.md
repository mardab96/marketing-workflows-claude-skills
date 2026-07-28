# Changelog

All notable changes to this pack.

## [1.0.0] - 2026-07-29

### Added

- Fifteen skills for marketing work that stalls after the first draft, each
  carrying explicit review criteria, a separate verification pass and a stop
  condition.
- `references/output-standard.md` and `references/skill-design-principles.md`,
  the standard every output in the pack is held to.
- `scripts/validate-skills.py`, which enforces the structural contract every
  `SKILL.md` has to meet.
- `scripts/claim_scan.py`, a deterministic extractor for numeric claims, links
  and hedges. It is a companion you run yourself on a draft, not something the
  skills call: skill folders travel alone, so nothing inside one can reach it.
  It finds number-shaped and hedge-shaped text and says so in its own docstring;
  it cannot tell you whether a sourced number is true.
- `examples/` with worked input and output for two of the skills, on
  invented companies rather than real engagements. Both runs end with criteria
  still failing, because a sample where everything passes demonstrates nothing.
- `scripts/check_examples.py`, which asserts that every worked example grades
  against its own skill's criteria quoted verbatim, and warns when a sample has
  no failing criterion at all.
- `playbooks/` covering the chains that work: idea to published asset, fixing an
  underperforming page, and turning raw material into copy.
