# Python Security Event Analysis

**Status:** Offline prototype results recorded December 3, 2026; original source, sanitized fixture and four final-project evidence figures published December 11, 2026.

**Academic context:** CBAS 361 — Cybersecurity Programming & Scripting Foundation, Clark College, Fall 2026. Final report submitted December 7, 2026.

[Reproduce the experiment](../projects/python-security-event-analysis/README.md).

## Scope
A Python CSV-based security-event analysis prototype processes exported authentication records and identifies a short burst of failed logons. This is a dataset-specific offline exercise, not a live SIEM or a production detection service.

## Method
Windows Security log auditing was checked before controlled authentication experiments in a Windows 11 VM. An isolated failed logon and three consecutive failures followed by a successful logon were generated; PowerShell extracted event XML fields to CSV. The Python standard-library script uses `csv.DictReader`, dictionaries, loops, conditionals and `datetime` to classify events 4624 and 4625, group failures by account and correlate them using a configurable threshold (default three failures within 300 seconds). Successful logon records can include service activity, not only interactive user sign-ins.

## Recorded test results
| Measure | Result |
|---|---|
| Input events | 16 |
| Successful logons | 12 |
| Failed logons | 4 |
| Alerts | 1 |
| Correlated records | 7437–7439 |
| Observed burst duration | 3.52 seconds |
| Dataset-specific detection assertions | 5/5 passed |
| Original exception scenarios | 3/3 passed (reported) |
| Closeout exception checks | 5/5 passed (recorded in verification file) |

The input-validation workflow checks required CSV fields including EventID, Timestamp, Account and RecordID, rejects missing values and requires timezone-aware timestamps. The closeout verification dated December 10 records identical output from the recovered original and sanitized datasets and five passing exception checks. The five embedded detection assertions cover an empty list, isolated failure, repeated failures, higher threshold and shorter time window.

## Publication boundary
The [reproducibility package](../projects/python-security-event-analysis/README.md) contains the recovered original source, sanitized CSV, expected output and verification record. Its README records the original and publication SHA-256 values separately. The original private dataset is not published. A repeated-failure alert is not proof of compromise; overlapping windows can generate overlapping alerts, reporting assumes UTC and embedded tests are fixture-specific. No live collection, production deployment or broader detection accuracy is claimed.

## Final-project evidence

- [Structured Windows authentication events](../evidence/fall-2026/CBAS361/CBAS361_Figure_1.png)
- [Detection output and five assertions](../evidence/fall-2026/CBAS361/CBAS361_Figure_2.png)
- [Invalid timestamp and exit code 1](../evidence/fall-2026/CBAS361/CBAS361_Figure_3.png)
- [Original dataset final SHA-256](../evidence/fall-2026/CBAS361/CBAS361_Figure_4.png)

[Privacy review and evidence manifest](../evidence/fall-2026/README.md).

## References
- [Microsoft audit logon](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/audit-logon)
- [Python CSV](https://docs.python.org/3/library/csv.html)
- [Python datetime](https://docs.python.org/3/library/datetime.html)

[Related PowerShell event collector](powershell-event-timeline-collector.md)
