# Methodology and Limitations

## CyberSentinel method
1. Read a line from the supplied text log.
2. Match the documented event format.
3. Count failed events by username and source IP.
4. Flag pairs meeting the configured threshold.
5. Report malformed lines separately.

## Limitations
- Counts the whole file, not a rolling time window.
- Does not establish whether activity is malicious.
- Does not enrich IP addresses or identify people.
- Does not handle every real-world log format.
- Does not provide production alerting, authentication, or secure log storage.
- A threshold-based alert can produce false positives and false negatives.

## Next improvements
- Add a configurable time window using parsed timestamps.
- Add structured JSON output.
- Add more unit tests for malformed and edge-case inputs.
- Add a clear data-retention and privacy policy before handling any real logs.
