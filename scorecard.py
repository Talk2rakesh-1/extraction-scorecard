"""Score structured model outputs against a labeled JSON object."""
import argparse
import json
from pathlib import Path


def score(reference, prediction):
    if not isinstance(reference, dict) or not isinstance(prediction, dict):
        raise ValueError("Both records must be JSON objects.")
    missing = sorted(reference.keys() - prediction.keys())
    unexpected = sorted(prediction.keys() - reference.keys())
    mismatched = sorted(
        key for key in reference.keys() & prediction.keys()
        if json.dumps(reference[key], sort_keys=True) !=
        json.dumps(prediction[key], sort_keys=True)
    )
    return dict(missing=missing, unexpected=unexpected, mismatched=mismatched,
                exact_match=not (missing or unexpected or mismatched))


def load(path):
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate JSON key.")
            result[key] = value
        return result

    def reject_constant(_):
        raise ValueError("Non-finite JSON number.")

    with path.open("rb") as stream:
        raw = stream.read(1_048_577)
    if len(raw) > 1_048_576:
        raise ValueError("Input exceeds 1 MiB.")
    return json.loads(raw, object_pairs_hook=unique, parse_constant=reject_constant)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference", type=Path)
    parser.add_argument("prediction", type=Path)
    args = parser.parse_args()
    try:
        report = score(load(args.reference), load(args.prediction))
    except (OSError, ValueError, RecursionError):
        parser.exit(2, "Invalid or unreadable JSON input.\n")
    print(json.dumps(report, indent=2))
    return 0 if report["exact_match"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
