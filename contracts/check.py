"""Validate every example against its schema. Valid ones must pass, invalid ones must fail."""
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).parent


def main() -> int:
    validators = {}
    for path in ROOT.glob("*.schema.json"):
        schema = json.loads(path.read_text())
        Draft202012Validator.check_schema(schema)
        name = path.name.removesuffix(".schema.json")
        validators[name] = Draft202012Validator(schema, format_checker=FormatChecker())

    if "date-time" not in FormatChecker().checkers:
        print("date-time checking unavailable: install contracts/requirements.txt")
        return 1

    failures, total = [], 0
    for expected in ("valid", "invalid"):
        for path in sorted((ROOT / "examples" / expected).glob("*.json")):
            total += 1
            errors = list(validators[path.name.split(".")[0]].iter_errors(json.loads(path.read_text())))
            if bool(errors) != (expected == "invalid"):
                failures.append(f"{path.relative_to(ROOT)}: expected {expected}")

    print("\n".join(failures) or f"OK: {len(validators)} schemas, {total} examples")
    return 1 if failures or not total else 0


if __name__ == "__main__":
    sys.exit(main())
