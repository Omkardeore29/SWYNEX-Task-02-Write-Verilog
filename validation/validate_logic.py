
import csv

INPUT = "input/practice-data.csv"

def validate_binary(value, field):
    if value not in ("0", "1"):
        raise ValueError(
            f"{field} must be 0 or 1; received {value!r}"
        )
    return int(value)


def controller(reset, enable, input_a, input_b):
    return int((not reset) and enable and input_a and input_b)


# Validate all 16 practice records
passed = 0

with open(INPUT, newline="") as f:
    for row in csv.DictReader(f):

        vals = {
            k: validate_binary(row[k], k)
            for k in ("reset", "enable", "input_a", "input_b")
        }

        observed = controller(**vals)
        expected = validate_binary(
            row["expected_output"], "expected_output"
        )

        assert observed == expected, (
            row["case_id"], expected, observed
        )

        passed += 1

assert passed == 16, f"Expected 16 records, found {passed}"

print(f"Practice-data validation: PASS ({passed}/16 records)")


# Test 1: Missing input
try:
    validate_binary("", "input_a")
    raise AssertionError("Missing input was not rejected")
except ValueError as e:
    print(f"Missing-input test: PASS ({e})")


# Test 2: Invalid input
try:
    validate_binary("2", "input_a")
    raise AssertionError("Invalid input was not rejected")
except ValueError as e:
    print(f"Constraint-violation test: PASS ({e})")
