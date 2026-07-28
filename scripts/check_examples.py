#!/usr/bin/env python3
"""Assert that every worked example checks its skill's own review criteria.

This exists because the defect it catches actually happened here twice. First a
sample was written against a softer, invented set of criteria than its skill
states, and then printed an all-pass verification table, which is the exact
behaviour the pack tells its users never to accept. Second, a criterion was
rewritten in a SKILL.md while a sample already quoted the old wording, so the
two drifted apart with nobody touching the sample at all.

An example that grades against criteria the skill does not have is worse than no
example, because a reader takes it as the demonstration of the mechanism.

This gate passes falsely when the criteria are quoted correctly and the verdicts
against them are wrong: it compares text, and it cannot read a page. Whether a
Pass is deserved is still a human's job. It also cannot tell a genuinely all-pass
run from a flattering one, so it warns rather than fails when nothing fails.

Usage:
    python3 check_examples.py
    python3 check_examples.py --selftest
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def criteria_of(skill_dir: Path) -> list[str]:
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    match = re.search(r"## Review criteria\n\n(.*?)(?=\n## Analysis workflow)", text, re.S)
    if not match:
        return []
    return [
        line.strip()
        for line in match.group(1).splitlines()
        if re.match(r"^\d+\.\s", line.strip())
    ]


def skill_for(example: Path, root: Path) -> Path | None:
    slug = example.name.replace("-sample.md", "")
    candidate = root / slug
    return candidate if (candidate / "SKILL.md").exists() else None


def check(root: Path = ROOT) -> tuple[list[str], list[str]]:
    examples_dir = root / "examples"
    errors: list[str] = []
    warnings: list[str] = []

    samples = sorted(examples_dir.glob("*-sample.md"))
    if not samples:
        errors.append("no worked examples found; the pack claims to ship them")
        return errors, warnings

    for sample in samples:
        skill_dir = skill_for(sample, root)
        if skill_dir is None:
            errors.append(f"{sample.name}: no skill folder matches this example's name")
            continue

        body = sample.read_text(encoding="utf-8")
        expected = criteria_of(skill_dir)
        if not expected:
            errors.append(f"{skill_dir.name}: no review criteria to check the example against")
            continue

        for item in expected:
            if item not in body:
                errors.append(
                    f"{sample.name}: criterion not quoted verbatim from {skill_dir.name}: {item[:60]}..."
                )

        # A sample where everything passes teaches nothing about the mechanism,
        # and is how the first version of these files flattered the pack.
        #
        # This looked for the bare token "fail" and was therefore dead on
        # arrival: the gate above REQUIRES the criteria be quoted verbatim, and
        # several criteria contain the word "fails" in their own text, so the
        # token was always present. One gate in this file disabled the other on
        # exactly the two samples it exists to police. Look for a verdict
        # instead, and look for it outside the quoted criteria.
        verdict_body = body
        for item in expected:
            verdict_body = verdict_body.replace(item, "")
        if not re.search(r"(\*\*Fail|\|\s*\**Fail|^Fail[.:]|\bfails? this\b)", verdict_body, re.I | re.M):
            warnings.append(
                f"{sample.name}: no criterion fails anywhere in this run. "
                f"Check it is honestly all-pass rather than flattering."
            )

    return errors, warnings


def selftest() -> int:
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        d = Path(tmp)
        (d / "examples").mkdir()

        # An example quoting a criterion the skill does not have must fail.
        skill = d / "fake-skill"
        skill.mkdir()
        (skill / "SKILL.md").write_text(
            "## Review criteria\n\n1. The real criterion.\n2. Another real one.\n\n## Analysis workflow\n\n1. x\n"
        )
        sample = d / "examples" / "fake-skill-sample.md"
        sample.write_text("1. The real criterion.\n2. A softer invented one.\nFail: something\n")

        errors, _ = check(d)
        assert any("Another real one" in e for e in errors), errors

        # Quoting both verbatim passes.
        sample.write_text("1. The real criterion.\n2. Another real one.\nFail: something\n")
        errors, warnings = check(d)
        assert not errors, errors
        assert not warnings, warnings

        # An all-pass sample warns.
        sample.write_text("1. The real criterion.\n2. Another real one.\nEverything passed.\n")
        errors, warnings = check(d)
        assert not errors and warnings, (errors, warnings)

    print("selftest OK: 3 checks passed")
    return 0


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()

    errors, warnings = check()
    for warning in warnings:
        print(f"WARNING: {warning}")
    if errors:
        print("\n".join(errors))
        return 1
    print("OK: every example checks its skill's own criteria, quoted verbatim")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
