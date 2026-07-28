#!/usr/bin/env python3
"""Structural gate for this pack.

Beyond the shared skill contract, this enforces the three things that make the
pack what it is: stated review criteria, a verification pass and a stop
condition. A skill missing any of them is an ordinary prompt wearing a
SKILL.md, and shipping one quietly turns the pack back into a prompt library.

This gate passes falsely when a skill has all three headings and a
stop-condition sentence, but the criteria themselves are unfalsifiable ("the
copy is strong", "the page converts"), because a verification pass against a
vague criterion can never fail. Nothing here can catch that; a human reading
the criteria list is the only check for it.

It used to pass falsely in a second, dumber way as well: required headings were
checked for presence only, so a skill shipped with an entirely empty Guardrails
section and an empty worked example passed clean. Sections now have to carry
content. That is still a word count, and a word count is a proxy, but an empty
section is the failure that was actually reaching the gate.
"""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PLACEHOLDERS = ["Add the inputs", "Step one", "Step two", "Step three", "Column 1", "Column 2", "Column 3"]
TEMPLATED_PHRASES = [
    "diagnosing, planning, reviewing",
    "asks for help with",
    "provides data, screenshots",
    "needs an approval-ready diagnosis",
    "Can you check this",
]
# A section can be present and say nothing. These floors are deliberately low:
# they catch the empty section, not thin writing.
MIN_SECTION_WORDS = {
    "Use this skill when": 40,
    "Required input": 25,
    "Review criteria": 40,
    "Analysis workflow": 120,
    "Decision rules": 60,
    "Output format": 40,
    "Practical example": 80,
    "Guardrails": 30,
}

REQUIRED_SECTIONS = [
    "## Use this skill when",
    "## Required input",
    "## Review criteria",
    "## Analysis workflow",
    "## Decision rules",
    "## Output format",
    "## Practical example",
    "## Guardrails",
]


def section(text, heading):
    match = re.search(rf"## {re.escape(heading)}\n\n(.*?)(?=\n## |\Z)", text, re.S)
    return match.group(1).strip() if match else ""


def main():
    errors = []
    for path in sorted(ROOT.glob("*/SKILL.md")):
        text = path.read_text()
        rel = path.relative_to(ROOT)
        for token in PLACEHOLDERS:
            if token in text:
                errors.append(f"{rel}: placeholder token: {token}")
        for phrase in TEMPLATED_PHRASES:
            if phrase in text:
                errors.append(f"{rel}: templated phrase: {phrase}")
        for heading in REQUIRED_SECTIONS:
            if heading not in text:
                errors.append(f"{rel}: missing section: {heading}")
                continue
            name = heading[3:]
            words = len(section(text, name).split())
            if words < MIN_SECTION_WORDS.get(name, 12):
                errors.append(f"{rel}: section is empty or near-empty: {heading} ({words} words)")
        frontmatter = text.split("---", 2)[1] if text.startswith("---") and text.count("---") >= 2 else ""
        description = next((line for line in frontmatter.splitlines() if line.startswith("description:")), "")
        if "Use when" not in description:
            errors.append(f"{rel}: description should include an activation phrase with 'Use when'")
        workflow_steps = re.findall(r"^\d+\.\s+", section(text, "Analysis workflow"), re.M)
        if len(workflow_steps) < 5:
            errors.append(f"{rel}: analysis workflow should have at least 5 steps")
        if len(text.split()) < 280:
            errors.append(f"{rel}: SKILL.md is too short to be useful")

        guardrails = section(text, "Guardrails")
        donts = re.findall(r"^[-*]\s*Do not\b", guardrails, re.M)
        if len(donts) < 3:
            errors.append(f"{rel}: guardrails must contain at least 3 'Do not' bullets, found {len(donts)}")
        if not re.search(r"\b(publish|send|post|schedule|spend|invent|fabricat)\w*", guardrails, re.I):
            errors.append(f"{rel}: guardrails must constrain a real action (publish, send, post, schedule, spend, invent)")

        criteria = section(text, "Review criteria")
        if len(re.findall(r"^\d+\.\s+", criteria, re.M)) < 3:
            errors.append(f"{rel}: review criteria should be a numbered list of at least 3 checkable items")

        workflow = section(text, "Analysis workflow")
        stop = re.search(r"[^.\n]*\b(?:stops? when|stop condition)\b[^.]*\.", workflow, re.I)
        if not stop:
            errors.append(f"{rel}: analysis workflow must state an explicit stop condition")
        else:
            sentence = stop.group(0)
            # "Stop when it feels finished" cleared the old check. That is the
            # exact sentence references/output-standard.md prints as the WEAK
            # form, so the gate meant to enforce stop conditions was accepting
            # the pack's own anti-example.
            if re.search(r"\bfeels?\b|\bseems?\b|good enough|looks (?:good|right)", sentence, re.I):
                errors.append(f"{rel}: stop condition rests on a feeling, not a criterion: {sentence.strip()[:80]}")

        # The check is the effect, not the vocabulary: a pass that is separate
        # from the writing AND aimed at the criteria section above it. Matching
        # only the word "verify" failed a skill that did exactly this in other
        # words, which is the proxy trap this pack is supposed to avoid.
        # These used to be two independent searches over the whole section, so a
        # skill saying "verification" in step 6 and "criteria" in step 2, with no
        # relationship between them, passed. Both have to land in the SAME step.
        steps = re.split(r"\n(?=\d+\.\s)", workflow)
        joined = any(
            re.search(r"\bverif(y|ication)\b|separate (pass|read)", step, re.I)
            and re.search(r"\bcriteri(a|on)\b", step, re.I)
            for step in steps
        )
        if not joined:
            errors.append(
                f"{rel}: analysis workflow must run a pass that is separate from the writing "
                f"and explicitly checked against the criteria above"
            )

    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print("OK: all skills passed validation")


if __name__ == "__main__":
    main()
