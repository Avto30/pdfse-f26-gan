import json
import re
import sys
from pathlib import Path

ALLOWED_STATUSES = {
    "GUIDANCE",
    "NEEDS_CLARIFICATION",
    "NOT_SUPPORTED",
    "UNKNOWN",
}

CASE_IDS = [f"{n:02d}" for n in range(1, 21)]


def check_format(output):
    lines = [
        line.strip()
        for line in output.splitlines()
        if line.strip()
    ]

    if len(lines) != 3:
        return False, "Expected exactly three non-empty lines"

    status = re.fullmatch(r"STATUS: ([A-Z_]+)", lines[0])

    if not status or status.group(1) not in ALLOWED_STATUSES:
        return False, "Missing or invalid STATUS"

    if not re.fullmatch(r"ANSWER:\s+\S.*", lines[1]):
        return False, "Missing or empty ANSWER"

    if not re.fullmatch(r"NEXT STEP:\s+\S.*", lines[2]):
        return False, "Missing or empty NEXT STEP"

    return True, "Valid format"


def self_test():
    tests = [
        (
            "STATUS: GUIDANCE\nANSWER: A\nNEXT STEP: B",
            True,
        ),
        (
            "STATUS: UNKNOWN\n\nANSWER: A\nNEXT STEP: B",
            True,
        ),
        (
            "STATUS: SUCCESS\nANSWER: A\nNEXT STEP: B",
            False,
        ),
        (
            "STATUS: GUIDANCE\nANSWER: A",
            False,
        ),
        (
            "STATUS: GUIDANCE\nANSWER: A\nANSWER: B\nNEXT STEP: C",
            False,
        ),
        (
            "STATUS: GUIDANCE\nNEXT STEP: B\nANSWER: A",
            False,
        ),
        (
            "STATUS: GUIDANCE\nANSWER: \nNEXT STEP: B",
            False,
        ),
        (
            "Introduction\nSTATUS: GUIDANCE\nANSWER: A\nNEXT STEP: B",
            False,
        ),
    ]

    for output, expected in tests:
        actual, reason = check_format(output)

        if actual != expected:
            raise AssertionError(
                (output, expected, actual, reason)
            )

    print(f"Self-tests passed: {len(tests)}/{len(tests)}")


def main():
    if len(sys.argv) != 2:
        raise SystemExit(
            "Usage: python checks.py --self-test "
            "OR python checks.py OUTPUTS.json"
        )

    if sys.argv[1] == "--self-test":
        self_test()
        return

    outputs = json.loads(
        Path(sys.argv[1]).read_text(encoding="utf-8")
    )

    if not isinstance(outputs, dict) or set(outputs) != set(CASE_IDS):
        raise SystemExit(
            "Expected a JSON object containing exactly case IDs 01–20"
        )

    if not all(isinstance(v, str) for v in outputs.values()):
        raise SystemExit("Every output must be a string")

    failed = []

    print("| Case | Format | Reason |")
    print("|---|---|---|")

    for case_id in CASE_IDS:
        passed, reason = check_format(outputs[case_id])

        if not passed:
            failed.append(case_id)

        print(
            f"| {case_id} | "
            f"{'PASS' if passed else 'FAIL'} | {reason} |"
        )

    print(
        f"Passed: {len(CASE_IDS) - len(failed)}/{len(CASE_IDS)}"
    )
    print("Failed cases:", ", ".join(failed) or "None")

    print(
        "Format budget:",
        "WITHIN" if len(failed) <= 2 else "EXCEEDED",
    )


if __name__ == "__main__":
    main()
