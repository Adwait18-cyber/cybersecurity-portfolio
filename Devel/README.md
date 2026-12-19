# Devel
A local Python tool for preparing JSON logs for bug reports. It replaces selected values with [REDACTED] while keeping surrounding context such as event names and status codes.

## Try the demo
Extract the entire folder. With Python 3.10 or newer installed, double-click Demo.bat on Windows or open a terminal in the extracted folder and run the following commands. No packages or accounts are required.

```sh
python devel.py sample.jsonl -o clean.jsonl
python -m unittest -v
```

Compare clean.jsonl with expected.jsonl. The synthetic sample contains two sensitive fields, one inline email and one bearer token. The original file stays unchanged. Pick a fresh output name for each run.

## Use your own rules
```sh
python devel.py events.json --check --key phone --key address
python devel.py events.json --key phone --key address -o review.json
```

Check mode prints counts only and exits with 1 for matches or 0 for no matches. A successful export returns 0. Errors return 2. The .jsonl and .ndjson extensions select one JSON value per nonblank line. Other extensions select a single JSON document.

## Check an export
Run the following after the demo command that creates clean.jsonl.

```sh
python devel.py sample.jsonl --check --json-report
python devel.py clean.jsonl --check --json-report
```

The first check finds four matches across three records and exits with 1. The second exits with 0 and prints the following summary.

```json
{"records": 3, "fields": 0, "emails": 0, "bearers": 0, "matches": 0}
```

The report contains counts only. Errors go to standard error and exit with 2. A field already equal to the literal marker `[REDACTED]` counts as masked. Reuse the same extra keys for both commands. A zero count means only that the configured rules found no remaining matches.

## How it works
1. Parse UTF-8 input and reject duplicate keys to avoid silently losing data.
2. Walk objects and arrays recursively. Match whole field names after removing spaces, underscores and hyphens and folding case. See DEFAULT in devel.py for the built-in list. A matched field counts once even if its value contains several nested records.
3. Mask common email addresses and bearer tokens in remaining string values. Serialize the result before creating a new file so malformed records produce no partial export.

## Limits
Review every export before sharing. Rules can miss secrets in free text, URLs, unusual formats and field names themselves. They may also hide harmless examples. Check mode processes JSON Lines one record at a time. Exports buffer the result, and ordinary JSON documents load in full. Serialization can reformat JSON and round decimal values. Use small, trusted local logs. Keep real logs out of source control.
