# File Integrity Monitor

## Purpose
This defensive learning project calculates SHA-256 digests for regular files in a directory, saves a baseline, and compares later scans.

- Added: present now but absent from the baseline.
- Modified: present in both scans but with a different digest.
- Deleted: present in the baseline but absent now.

## Run

```bash
python -m src.file_integrity_monitor init ./example_directory
python -m src.file_integrity_monitor check ./example_directory
```

The default baseline is .fim-baseline.json inside the monitored directory. Use --manifest to choose another path inside that directory. Check returns 0 when unchanged and 1 when changes are found.

## Method
Files are read in chunks, hashed with SHA-256, and stored by relative path in a JSON manifest. A later scan compares paths and digests.

## Limitations
- A hash change does not tell you who changed a file or whether the change was authorised.
- The baseline must be protected; an attacker who can alter both data and baseline may conceal changes.
- Symbolic links are skipped. Permissions, ownership, timestamps, and extended attributes are not monitored.
- This is an educational tool, not a production endpoint-security product.
- Only monitor directories you own or are authorised to monitor.

## Further learning
- Add tests for nested directories and empty files.
- Export reports as JSON or CSV.
- Explain why a trusted baseline should be stored separately and protected.