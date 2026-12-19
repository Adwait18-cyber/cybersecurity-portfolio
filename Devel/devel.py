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
                if item != MASK:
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


def process(source, extra=(), *, check=False):
    keys = DEFAULT.union(map(normalize, extra))
    counts = Counter()
    lines = source.suffix.lower() in {".jsonl", ".ndjson"}
    output = []
    with source.open(encoding="utf-8-sig") as stream:
        records = stream if lines else [stream.read()]
        for record in records:
            if lines and not record.strip():
                continue
            value = json.loads(record, object_pairs_hook=unique, parse_constant=reject_constant)
            clean = redact(value, keys, counts)
            # Validate numeric values in both modes, including overflow such as 1e999.
            encoded = json.dumps(clean, indent=None if lines else 2, allow_nan=False)
            counts["records"] += 1
            if not check:
                output.append(encoded)
    if not counts["records"]:
        raise ValueError("empty input")
    return ("" if check else "\n".join(output) + "\n"), counts


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("--key", action="append", default=[], help="Extra field to hide. Repeat as needed.")
    parser.add_argument("--json-report", action="store_true", help="Print summary counts as JSON.")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true", help="Report counts only. Exit 1 for matches.")
    mode.add_argument("-o", "--output", type=Path, help="Create a new redacted file.")
    args = parser.parse_args(argv)
    try:
        result, counts = process(args.source, args.key, check=args.check)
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
    report = {key: counts[key] for key in ("records", "fields", "emails", "bearers")}
    report["matches"] = report["fields"] + report["emails"] + report["bearers"]
    if args.json_report:
        print(json.dumps(report))
    else:
        print("Records {records} | Sensitive fields {fields} | Inline emails {emails} | "
              "Bearer tokens {bearers}".format(**report))
    return int(args.check and report["matches"] > 0)


if __name__ == "__main__":
    sys.exit(main())
