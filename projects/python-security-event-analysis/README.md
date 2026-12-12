# Python Security Event Analysis — reproducibility package

CBAS 361 — Cybersecurity Programming & Scripting Foundation, Fall 2026, Clark College. Final report submitted December 7, 2026. See [case study](../../docs/python-security-event-analysis.md).

## Run

Use Python 3.11 or later (standard library only). From this directory:

```sh
python analyze_events.py
```

Expected output: 16 records, 12 successful logons, four failed logons, one alert for records 7437–7439 in 3.52 seconds, five validation tests passed. See [expected output](expected-output.txt) and [closeout verification](verification.txt).

## Provenance and privacy

`analyze_events.py` is the unchanged recovered source. The CSV is derived from the original controlled Windows lab export: the only byte-level substitution replaces the lab VM hostname in eight Domain fields with `LAB-WINDOWS`. No event timestamps, accounts, IDs, logon types or status values were altered. Original and sanitized runs produced identical output.

| Artifact | SHA-256 |
|---|---|
| Original private CSV | `1453f09109f668c6e3255fdd1b96d72e7f3a2867990d365a955a0ceb99a6a5b5` |
| Published CSV copy | `043d4cfdd311da70b6389b1fb57ac19980540384c196b85bf45cc1afc4259fb4` |
| Original and published Python source | `0c75122ac705afbc3300900ac21f787ca07ef96369fc0a9d5f6929212860bb04` |

The original CSV hash matches the submitted final checksum screenshot; the original CSV is not included in the publication package.

## Limitations

Offline, dataset-specific prototype. The default threshold is three failed logons in 300 seconds per account. Overlapping windows can produce overlapping alerts. A failure burst is not proof of compromise. Timestamp input must be timezone-aware; reporting assumes UTC without converting arbitrary offsets. The five embedded assertions depend on the experimental fixture; they are not a general test suite. Use normal Python execution (not `-O`, which disables assertions). This is not a live collection system or a production detection service.
