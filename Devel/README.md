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

## How it works
1. Parse UTF-8 input and reject duplicate keys to avoid silently losing data.
2. Walk objects and arrays recursively. Match whole field names after removing spaces, underscores and hyphens and folding case. See DEFAULT in devel.py for the built-in list. A matched field counts once even if its value contains several nested records.
3. Mask common email addresses and bearer tokens in remaining string values. Serialize the result before creating a new file so malformed records produce no partial export.

## Limits
Review every export before sharing. Rules can miss secrets in free text, URLs, unusual formats and field names themselves. They may also hide harmless examples. The tool reads the file into memory, reformats JSON and can round decimal values. Use small, trusted local logs. Keep real logs out of source control.
