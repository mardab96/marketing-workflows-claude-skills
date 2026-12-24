# Changelog

All notable changes to this pack.

## [1.0.1] - 2026-10-12

- `paid-ads-readout` example labelled as illustrative.
- Semantic corrections (2026-10-12 review): `weekly-report-decisions` now allows up to three decisions (fewer when stated, never padded) in the skill, example heading and playbook; `recording-to-assets` handles untimed transcripts and permits only clearly indicated omissions in quotes; `linkedin-asset-post` makes delivery route-aware and conditions platform claims on LinkedIn's current guidance; `landing-page-rewrite` and `seo-article-refresh` require pasted full text (a URL alone is not enough); `newsletter-issue-rewrite` action placement rule uses the 120-word count; `customer-words-to-copy` no longer reports unverifiable occurrence counts; `ad-angle-generator` example rank fixed.
- `scripts/claim_scan.py` (2026-10-12 helper repair): `4.8/5` was listed as `4` and `0.5` as a date; a decimal is now a claim and a ratio stays whole. `3.5 million` was listed twice, once as the bare word "million". Spaced thousands (`1 200`, `$1 200 000`, no-break space too) were split into separate numbers. A year-looking count such as `1999 customers` was left out of the summary total; it is now counted, and ISO dates (`2026-10-12`) are matched whole. A link no longer keeps the sentence punctuation after it. YAML front matter and fenced code blocks are skipped and listed under "Not scanned, on purpose" (a claim inside a front matter field such as `description:` is therefore not scanned; a fence that is never closed is scanned as text, with a warning). A directory or a file that is not UTF-8 now exits 2 with a message instead of a traceback; a BOM is accepted.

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
