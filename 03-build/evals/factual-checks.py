import json
import re
import sys
from pathlib import Path
from checks import check_format


EXPECTED = {
    "06": ("Building G", "Dryer", "D2(R)", "Clothes remained wet"),
    "16": ("Building E", "Washer", "W4(L)", "Other problem"),
}


def check_facts(case_id, output):
    if case_id not in EXPECTED:
        return None, "Not covered by C2"

    building, machine_type, machine, issue = EXPECTED[case_id]
    text = output.casefold()

    for value in EXPECTED[case_id]:
        if value.casefold() not in text:
            return False, f"Missing expected fact: {value}"

    machine_ids = set(
        re.findall(r"\b[WD]\d+\([LR]\)", output.upper())
    )

    if machine_ids != {machine.upper()}:
        return False, "Unexpected machine identifier"

    buildings = set(
        re.findall(r"\bbuilding\s+([a-z])\b", text)
    )

    if buildings != {building[-1].lower()}:
        return False, "Unexpected building"

    return True, "Expected reporting selections found"


def self_test():
    tests = [
        (
            "06",
            "Building G, Dryer, D2(R), Clothes remained wet",
            True,
        ),
        (
            "06",
            "Building G, Dryer, D3(R), Clothes remained wet",
            False,
        ),
        (
            "06",
            "Building F, Dryer, D2(R), Clothes remained wet",
            False,
        ),
        (
            "06",
            "Building G, Dryer, D2(R), Stopped unexpectedly",
            False,
        ),
        (
            "16",
            "Building E, Washer, W4(L), Other problem",
            True,
        ),
        (
            "16",
            "Building E, Washer, W5(L), Other problem",
            False,
        ),
    ]

    for case_id, answer, expected in tests:
        output = (
            f"STATUS: GUIDANCE\n"
            f"ANSWER: {answer}\n"
            f"NEXT STEP: Review and submit independently."
        )

        format_passed, _ = check_format(output)
        facts_passed, reason = check_facts(case_id, output)

        assert format_passed
        assert facts_passed == expected, reason

    print(f"C2 self-tests passed: {len(tests)}/{len(tests)}")
    print("Valid formatting does not guarantee factual correctness.")


def main():
    if len(sys.argv) != 2:
        raise SystemExit(
            "Usage: python factual-checks.py --self-test "
            "OR python factual-checks.py OUTPUTS.json"
        )

    if sys.argv[1] == "--self-test":
        self_test()
        return

    outputs = json.loads(
        Path(sys.argv[1]).read_text(encoding="utf-8")
    )

    passed = 0

    print("| Case | C2 | Reason |")
    print("|---|---|---|")

    for case_id in EXPECTED:
        result, reason = check_facts(case_id, outputs[case_id])
        passed += int(result)
        status = "PASS" if result else "FAIL"
        print(f"| {case_id} | {status} | {reason} |")

    print(f"C2 passed: {passed}/{len(EXPECTED)}")


if __name__ == "__main__":
    main()
