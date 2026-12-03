# Python Security Event Analysis

**Status:** Offline prototype results recorded December 3, 2026; source and reproducibility package pending publication.

## Scope
A Python CSV-based security-event analysis prototype processes exported authentication records and identifies a short burst of failed logons. This is a dataset-specific offline exercise, not a live SIEM or a production detection service.

## Recorded test results
| Measure | Result |
|---|---|
| Input events | 16 |
| Successful logons | 12 |
| Failed logons | 4 |
| Alerts | 1 |
| Correlated records | 7437–7439 |
| Observed burst duration | 3.52 seconds |
| Input-validation cases | 5/5 passed |
| Exception scenarios | 3/3 passed |

The input-validation workflow checks required CSV fields including EventID, Timestamp, Account and RecordID, rejects missing values and requires timezone-aware timestamps. Reported results are from the original local test; the exact final implementation and fixture have not been independently retrieved or rerun for this publication.

## Publication boundary
The final source file, sanitized fixture, expected output, exact detection configuration and test evidence must be recovered and reviewed before claiming a reproducible release. No substitute implementation is presented as the tested original. No live collection, production deployment or broader detection accuracy is claimed.

[Related PowerShell event collector](powershell-event-timeline-collector.md)
