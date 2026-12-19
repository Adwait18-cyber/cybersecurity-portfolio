"""Redact selected fields from JSON or JSON Lines files locally."""
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

MASK = "[REDACTED]"
DEFAULT = set("""password passwd pwd secret clientsecret apikey token accesstoken
refreshtoken idtoken authorization proxyauthorization cookie setcookie sessionid
privatekey email xapikey""".split())
EMAIL = re.compile(r"[\w.+%-]+@[\w.-]+\.[\w-]+")
BEARER = re.compile(r"\bBearer\s+[A-Za-z0-9._~+/=-]+", re.I)


def normalize(key):
    return re.sub(r"[-_\s]", "", key.casefold())


def redact(value, keys, counts):
    if isinstance(value, dict):
        result = {}
        for key, item in value.items():
            if normalize(key) in keys:
                result[key] = MASK
                counts["fields"] += 1
            else:
                result[key] = redact(item, keys, counts)
        return result
    if isinstance(value, list):
        return [redact(item, keys, counts) for item in value]
    if isinstance(value, str):
        for rule, label in [(BEARER, "bearers"), (EMAIL, "emails")]:
            value, hits = rule.subn(MASK, value)
            counts[label] += hits
    return value


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON keys")
    return obj


def reject_constant(_):
    raise ValueError("invalid number")


def process(source, extra=()):
    keys = DEFAULT.union(map(normalize, extra))
    counts = Counter()
    lines = source.suffix.lower() in {".jsonl", ".ndjson"}
    data = source.read_text(encoding="utf-8-sig")
    records = data.split("\n") if lines else [data]
    output = []
    for record in records:
        if lines and not record.strip():
            continue
        value = json.loads(record, object_pairs_hook=unique, parse_constant=reject_constant)
        clean = redact(value, keys, counts)
        output.append(json.dumps(clean, indent=None if lines else 2, allow_nan=False))
    if not output:
        raise ValueError("empty input")
    return "\n".join(output) + "\n", counts


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--key", action="append", default=[], help="Extra field to hide. Repeat as needed.")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Report counts only. Exit 1 for matches.")
    mode.add_argument("-o", "--output", type=Path, help="Create a new redacted file.")
    args = parser.parse_args(argv)
    try:
        result, counts = process(args.source, args.key)
        if args.output:
            with args.output.open("x", encoding="utf-8") as target:
                target.write(result)
    except FileExistsError:
        print("Output already exists. Choose a new filename.", file=sys.stderr)
        return 2
    except (ValueError, RecursionError):
        print("Invalid, ambiguous or unsupported JSON. No output written.", file=sys.stderr)
        return 2
    except OSError:
        print("File operation failed. Check paths, permissions and disk space.", file=sys.stderr)
        return 2
    print(f"Sensitive fields {counts['fields']} | Inline emails {counts['emails']} | Bearer tokens {counts['bearers']}")
    return int(args.check and bool(sum(counts.values())))


if __name__ == "__main__":
    sys.exit(main())
