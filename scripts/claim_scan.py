#!/usr/bin/env python3
"""Extract the checkable claims from a draft, so a verification pass starts
from a list rather than from whatever the eye happened to land on.

WHAT THIS MISSES, stated up front because a scanner that oversells itself is
worse than no scanner. This finds number-shaped and hedge-shaped text. It does
not and cannot find:

  * a claim with no number and no hedge in it ("our customers renew", "the
    fastest option on the market"),
  * a number that is correct in the draft and wrong about the world,
  * a quote that has drifted from its source, since the source is not here,
  * an implied comparison ("far cheaper") with nothing to compare against.

So a clean run means "nothing number-shaped is unaccounted for", never "this
draft is true". The list is a floor for the verification pass, not the pass.

Usage:
    python3 claim_scan.py draft.md
    python3 claim_scan.py draft.md --json
    python3 claim_scan.py --selftest
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# Digit-form claims: money, percentages, multipliers, magnitudes, bare figures.
# Ranges are matched whole so "1,000-2,000" does not shatter into "1" and "000".
NUMBER = re.compile(
    r"""(?<![\w/.-])
    (?:
        [$£€]\s?\d[\d,.]*\s?(?:[kKmMbB]\b|million|billion|thousand)?
          (?:\s?[-–]\s?[$£€]?\s?\d[\d,.]*\s?(?:[kKmMbB]\b|million|billion|thousand)?)?
      | \d[\d,.]*\s?%(?:\s?[-–]\s?\d[\d,.]*\s?%)?
      | \d[\d,.]*\s?[xX](?![\w])
      | \d[\d,.]*\s?(?:times|percent|percentage points)\b
      | \d[\d,.]*\s?(?:[kKmMbB]\b|million|billion|thousand)
      | \d[\d,.]*\s?[-–]\s?\d[\d,.]*
      | \d[\d,.]*
    )
    (?![\w/-])""",
    re.X,
)

# Numbers written as words. This is the evasion a careful writer reaches for,
# and the first version of this script was blind to it while the pack's own
# worked example used exactly that form.
WORD_UNITS = (
    r"zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|"
    r"thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|"
    r"thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion"
)
WORD_NUMBER = re.compile(
    rf"""\b
    (?:(?:{WORD_UNITS})(?:[\s-](?:{WORD_UNITS}))*)
    (?:\s+(?:percent|per\ cent|percentage\ points|times|
             (?:out\ of|in)\ (?:{WORD_UNITS})|
             (?:pounds?|euros?|dollars?|pence|cents)))?
    \b""",
    re.X | re.I,
)
# A lone small word-number is usually counting sections, not making a claim.
# Keep it only when a claim-shaped tail or a scale word is attached.
WORD_NUMBER_KEEP = re.compile(
    r"(percent|per cent|percentage points|times|out of|\bin (?:ten|five|four|three|two)\b|"
    r"hundred|thousand|million|billion|pounds?|euros?|dollars?|pence|cents)", re.I
)

FRACTIONAL = re.compile(
    rf"\b(?:a|one|{WORD_UNITS})\s+"
    r"(?:thirds?|quarters?|halves|half|fifths?|sixths?|eighths?|tenths?)\b",
    re.I,
)

LINK = re.compile(r"https?://[^\s<>\])\"']+")

HEDGES = (
    "up to", "as much as", "industry standard", "studies show", "research shows",
    "most companies", "everyone knows", "typically", "generally", "usually",
    "often", "proven", "guaranteed", "best in class", "leading", "significantly",
    "dramatically", "massively", "far more", "far less", "the fastest",
)
# Word boundaries matter: without them "often" fires inside "softened" and
# "proven" fires inside "unproven", which is a sentence disclaiming the claim.
HEDGE_RES = [(h, re.compile(rf"(?<!\w){re.escape(h)}(?!\w)", re.I)) for h in HEDGES]

DATEISH = re.compile(r"^(19|20)\d{2}$|^\d{1,2}[./]\d{1,2}([./]\d{2,4})?$")
# A value carrying any of these is a claim, never a date, whatever its digits
# look like. Without this guard "We grew 12.5%." was filed as a date and then
# dropped from the actionable total entirely.
HAS_UNIT = re.compile(r"[%$£€]|[xX]$|\b(?:times|percent|per cent|percentage points|"
                      r"[kKmMbB]|million|billion|thousand|pounds?|euros?|dollars?)\b", re.I)
# Markdown list markers and heading numbers are structure, not claims.
LIST_MARKER = re.compile(r"^\s{0,3}(?:[-*+]\s|\d{1,3}[.)]\s)")


def strip_noise(line: str) -> str:
    """Remove the parts of a line that cannot carry a claim: URLs (query
    strings are full of digits) and inline code."""
    line = LINK.sub(" ", line)
    line = re.sub(r"`[^`]*`", " ", line)
    return line


def sentences(text: str) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    for lineno, raw in enumerate(text.splitlines(), start=1):
        stripped = raw.strip()
        if not stripped:
            continue
        body = LIST_MARKER.sub("", raw).strip()
        body = strip_noise(body)
        if not body:
            continue
        for part in re.split(r"(?<=[.!?])\s+", body):
            part = part.strip()
            if part:
                out.append((lineno, part))
    return out


def scan(text: str) -> dict:
    numbers, links, hedges = [], [], []
    seen: set[tuple[int, str]] = set()

    def add_number(lineno: int, value: str, sentence: str, form: str) -> None:
        value = value.rstrip(".,;:")
        if not value:
            return
        key = (lineno, value.lower())
        if key in seen:
            return
        seen.add(key)
        numbers.append(
            {
                "line": lineno,
                "value": value,
                "sentence": sentence,
                "form": form,
                "likely_date": bool(DATEISH.match(value)) and not HAS_UNIT.search(value),
            }
        )

    for lineno, sentence in sentences(text):
        for match in NUMBER.finditer(sentence):
            add_number(lineno, match.group(0).strip(), sentence, "digits")

        for match in WORD_NUMBER.finditer(sentence):
            value = match.group(0).strip()
            if WORD_NUMBER_KEEP.search(value):
                add_number(lineno, value, sentence, "words")

        for match in FRACTIONAL.finditer(sentence):
            add_number(lineno, match.group(0).strip(), sentence, "words")

        for phrase, pattern in HEDGE_RES:
            if pattern.search(sentence):
                hedges.append({"line": lineno, "phrase": phrase, "sentence": sentence})

    for lineno, line in enumerate(text.splitlines(), start=1):
        for match in LINK.finditer(line):
            links.append({"line": lineno, "url": match.group(0)})

    return {"numbers": numbers, "links": links, "hedges": hedges}


def report(result: dict) -> str:
    lines = []
    claims = [n for n in result["numbers"] if not n["likely_date"]]
    dates = [n for n in result["numbers"] if n["likely_date"]]

    lines.append(f"Numeric claims to source: {len(claims)}")
    for item in claims:
        tag = "" if item["form"] == "digits" else "  [written as words]"
        lines.append(f"  line {item['line']}: {item['value']}{tag}  |  {item['sentence']}")

    if dates:
        lines.append("")
        lines.append(f"Looks like a year or a date, check anyway: {len(dates)}")
        for item in dates:
            lines.append(f"  line {item['line']}: {item['value']}")

    lines.append("")
    lines.append(f"Links to verify: {len(result['links'])}")
    for item in result["links"]:
        lines.append(f"  line {item['line']}: {item['url']}")

    lines.append("")
    lines.append(f"Hedges and unsourced authority: {len(result['hedges'])}")
    for item in result["hedges"]:
        lines.append(f"  line {item['line']}: \"{item['phrase']}\"  |  {item['sentence']}")

    lines.append("")
    total = len(claims) + len(result["links"]) + len(result["hedges"])
    lines.append(f"{total} items need a source, a gap marker or a cut before this ships.")
    lines.append("A clean run means nothing number-shaped is unaccounted for. It does not")
    lines.append("mean the draft is true: see the note at the top of this script.")
    return "\n".join(lines)


def selftest() -> int:
    checks = 0

    # 1. Happy path, digit forms.
    r = scan("We cut cost per lead by 42% in Q3.\nRevenue grew 3x after the change.\n")
    assert sorted(n["value"] for n in r["numbers"] if not n["likely_date"]) == ["3x", "42%"], r["numbers"]
    checks += 1

    # 2. The adversarial file that the first version of this script failed on
    #    entirely. Every line here was a miss or a false positive.
    adversarial = (
        "We softened the claim after review.\n"
        "Nothing here is unproven or misleading.\n"
        "Conversion rose forty-two percent last quarter.\n"
        "Total spend was a little over eight thousand euros.\n"
        "Cost fell from 1,000-2,000 per month.\n"
        "Signups are up by a third.\n"
        "The new build is 3.5 times faster.\n"
        "Nine out of ten customers renewed.\n"
        "See https://example.com/a?x=1 for the study.\n"
    )
    r = scan(adversarial)
    found = {n["value"].lower() for n in r["numbers"]}

    # Spelled-out numbers are caught.
    assert any("forty-two percent" in v for v in found), found
    assert any("eight thousand" in v for v in found), found
    assert any("nine out of ten" in v for v in found), found
    assert "a third" in found, found
    checks += 1

    # A multiplier is a claim, not a date. The old DATEISH rule ate this one.
    assert any(v.startswith("3.5") for v in found), found
    assert not any(n["likely_date"] for n in r["numbers"] if n["value"].startswith("3.5"))
    checks += 1

    # A range stays whole instead of shattering into "1" and "000".
    assert any("1,000" in v and "2,000" in v for v in found), found
    checks += 1

    # No false hedges: "often" inside "softened", "proven" and "leading" inside
    # "unproven or misleading" must not fire.
    hedge_lines = {h["line"] for h in r["hedges"]}
    assert 1 not in hedge_lines and 2 not in hedge_lines, r["hedges"]
    checks += 1

    # A URL query string is not a numeric claim.
    assert not any(n["line"] == 9 for n in r["numbers"]), r["numbers"]
    assert len(r["links"]) == 1
    checks += 1

    # 3. Regressions found by an independent audit of this script. Every line
    #    below was either silently missed or misfiled by an earlier version.
    audited = (
        "Uptime is 99.99%.\n"
        "We grew 12.5%.\n"
        "Nine in ten renewed.\n"
        "Four fifths upgraded.\n"
        "It costs twenty-five pounds a seat.\n"
        "Published 2024 by the team.\n"
    )
    r = scan(audited)
    by_line = {n["line"]: n for n in r["numbers"]}

    # A percentage ending a sentence is the commonest shape a marketing number
    # takes. It was losing its percent sign and being filed as a date, which
    # dropped it out of the actionable total entirely.
    assert by_line[1]["value"] == "99.99%" and not by_line[1]["likely_date"], r["numbers"]
    assert by_line[2]["value"] == "12.5%" and not by_line[2]["likely_date"], r["numbers"]

    # Word-form claims the earlier pattern walked straight past.
    assert by_line[3]["value"].lower() == "nine in ten", r["numbers"]
    assert by_line[4]["value"].lower() == "four fifths", r["numbers"]
    assert by_line[5]["value"].lower() == "twenty-five pounds", r["numbers"]

    # A bare year with no unit on it is still a date.
    assert by_line[6]["likely_date"], r["numbers"]
    checks += 1

    # 4. Real hedges still fire.
    r = scan("Studies show most companies waste up to $12k a year.\n")
    assert {"studies show", "most companies", "up to"} <= {h["phrase"] for h in r["hedges"]}
    checks += 1

    # 5. Structure is not a claim: list markers and headings.
    r = scan("## 3 things to fix\n\n1. Fix the hero.\n2. Fix the CTA.\n- one more\n")
    assert [n["value"] for n in r["numbers"]] == ["3"], r["numbers"]
    checks += 1

    # 6. Nothing in, nothing out.
    assert scan("Nothing to see here.\n") == {"numbers": [], "links": [], "hedges": []}
    checks += 1

    # 7. A number glued to a word is part of a name.
    assert scan("The GPT4 model.")["numbers"] == []
    checks += 1

    print(f"selftest OK: {checks} checks passed")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("draft", nargs="?", help="path to the draft to scan")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--selftest", action="store_true", help="run the built-in tests")
    args = parser.parse_args()

    if args.selftest:
        return selftest()

    if not args.draft:
        parser.error("give me a draft to scan, or --selftest")

    path = Path(args.draft)
    if not path.exists():
        print(f"no such file: {path}", file=sys.stderr)
        return 2

    result = scan(path.read_text(encoding="utf-8"))
    print(json.dumps(result, indent=2) if args.json else report(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
