"""File-based test runner for the Caesar and Vigenere ciphers."""
import json
from pathlib import Path
from cipher import process_message

ROOT = Path(__file__).resolve().parent
INPUT_DIR = ROOT / "tests" / "input"
OUTPUT_DIR = ROOT / "tests" / "output"


def load_test_input(path):
    """Load one JSON test definition from a .txt file."""
    with path.open(encoding="utf-8") as file:
        return json.load(file)


def load_expected_output(path):
    """Load expected output, removing only the file-ending newline."""
    return path.read_text(encoding="utf-8").removesuffix("\n")


def find_test_files():
    """Find and sort all test input files."""
    return sorted(INPUT_DIR.glob("test*.txt"))


def run_one_test(input_file):
    """Run one test and return status, expected, and actual values."""
    expected_file = OUTPUT_DIR / input_file.name
    if not expected_file.exists():
        return False, "<missing expected-output file>", "<test not run>"

    data = load_test_input(input_file)
    expected = load_expected_output(expected_file)

    try:
        actual = process_message(
            data["algorithm"],
            data["operation"],
            data["message"],
            data["key"],
        )
    except ValueError as error:
        if data.get("expected_error"):
            actual = f"ERROR: {error}"
        else:
            actual = f"UNEXPECTED ERROR: {error}"

    return actual == expected, expected, actual


def print_test_result(name, passed, expected, actual):
    """Print the outcome of a test."""
    print(f"[{'PASS' if passed else 'FAIL'}] {name}")
    if not passed:
        print(f"       Expected: {expected!r}")
        print(f"       Actual:   {actual!r}")


def run_all_tests():
    """Run every input/output pair and print a summary."""
    files = find_test_files()
    passed_count = 0

    if not files:
        print("No tests found.")
        return False

    for input_file in files:
        try:
            passed, expected, actual = run_one_test(input_file)
        except (KeyError, json.JSONDecodeError, OSError) as error:
            passed, expected, actual = False, "<valid test data>", f"TEST ERROR: {error}"

        print_test_result(input_file.name, passed, expected, actual)
        passed_count += int(passed)

    print(f"\nSummary: {passed_count}/{len(files)} tests passed.")
    return passed_count == len(files)


if __name__ == "__main__":
    raise SystemExit(0 if run_all_tests() else 1)
