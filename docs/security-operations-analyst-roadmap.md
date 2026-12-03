# Security Operations Project Roadmap

**Status:** Published milestones, verified PowerShell collector, and pending technical extensions

This roadmap separates verified deliverables from planned work. The read-only PowerShell event timeline collector has been saved, tested on the source Windows host and published; its associated naturally occurring event case study remains private pending review. A separate controlled security-event investigation and additional isolation checks are still outstanding; Windows 11 / Kali bidirectional ICMP connectivity was verified November 19, 2026. Other milestones remain plans until their outputs have been documented and verified.

## Current evidence

- [Linux baseline assessment](https://github.com/bemerson24/ubuntu-wsl2-security-baseline): permissions, processes, listening sockets, services, logs and DNS/HTTPS checks.
- [Pi-hole investigations](https://github.com/bemerson24/raspberry-pi-pihole): DNS observations, VPN comparisons and HTTPS dashboard recovery, with unresolved causes identified.
- [Endpoint TCP/TLS analysis](tcp-tls-session-analysis-2026-11-03.md): published November 3; TCP handshake, per-connection TLS parameters and HTTP response observations.
- [Current VirtualBox lab](windows11-kali-cyberlab-validation-2026-11-19.md): following recurring stalls in the earlier Windows 10 guest, the primary Windows testing environment moved to Windows 11 Enterprise Evaluation, paired with Kali on `CyberLab` (`192.168.77.10/24` and `192.168.77.20/24`). Bidirectional ICMP checks passed November 19 with NAT disabled, and neither guest showed an IPv4 default route. Full isolation, particularly IPv6, is **not** yet verified. The [historical Windows 10 / Kali `soc-lab` investigation](lab-network-validation.md) and unresolved NEM/WHPX performance observations remain documented separately.

- [Read-only PowerShell event timeline collector](powershell-event-timeline-collector.md): tested Windows PowerShell 5.1 function for IDs 400/403/4104, with a known-event query, empty window, input rejection, simulated access-denial test and a verified packaged-script run; cross-host testing pending.
- [VirtualBox NEM/WHPX performance investigation](virtualbox-nem-whpx-issue-report-2026-11-15.md): documented version/build, log evidence and recovery observations, with root cause unresolved; [my November 16 contribution to VirtualBox issue #972](https://github.com/VirtualBox/virtualbox/issues/972#issuecomment-6924524139) is published and awaiting maintainer feedback.

These results concern my personal endpoints and lab environments. They do not represent production SOC operations.

## Planned milestones

| Milestone | Deliverable | Acceptance criteria |
|---|---|---|
| Virtual lab isolation validation | Current Windows 11 / Kali topology, completed IPv4 reachability evidence and remaining isolation tests | Preserve November 19 bidirectional ICMP evidence; assess IPv6 and other possible network paths before claiming full isolation |
| Windows event-log investigation | Sanitized events and an investigation timeline | Event sources, timestamps and identifiers support the stated conclusion; alternative explanations documented |
| PowerShell collection | Read-only collection or parsing script | Documented inputs, error handling and reproducible sample output |
| SIEM/KQL investigation | Queries against identified sample or lab data | Queries run against the stated dataset; findings, field assumptions and false-positive considerations explained |
| Endpoint and identity investigation | Benign scenario or public-data case study | Evidence sources correlated; findings separated from hypotheses; escalation and response rationale documented |
| Email and phishing analysis | Header/URL analysis and triage checklist | Safe sample handling, evidence references and clear disposition rationale |
| Incident-response documentation | Triage checklist, evidence log, runbook and remediation tracker | Decision points, approval boundaries and recovery verification defined |

## Status

- [x] Publish the Linux baseline assessment.
- [x] Publish DNS/VPN and HTTPS troubleshooting case studies.
- [x] Publish the November 3 endpoint Wireshark investigation.
- [x] Verify Windows 11 / Kali bidirectional IPv4 ICMP connectivity on `CyberLab` with NAT disabled (November 19).
- [ ] Complete broader virtual-lab isolation validation, including IPv6 and other potential routes.
- [ ] Publish a controlled Windows event-log investigation using benign activity, actual event evidence, competing explanations and a documented triage/disposition.
- [x] Publish a read-only PowerShell collection/parsing script, with documented inputs, simulated error-path testing, reproducible event counts and a packaged-file validation on the source host.
- [ ] Publish a SIEM/KQL investigation.
- [ ] Publish endpoint/identity and phishing case studies.
- [ ] Publish an incident-response runbook.


## Security investigation milestones — December 2026

- [Network isolation and firewall validation](cyberlab-firewall-validation-2026-11-25.md): scoped ICMP and TCP firewall tests, packet capture comparison, cleanup and restart persistence. Active IPv6 and broader containment remain unverified.
- [Python security event analysis](python-security-event-analysis.md): offline authentication-event analysis results documented; original source, fixture and reproducibility package pending.
- [Security Onion historical PCAP investigation](security-onion-pcap-investigation-2026-12-02.md): Zeek connection/HTTP correlation verified; Suricata alert generation and indexing not established.

These extend existing security operations work rather than represent a production SOC deployment. The next phase prioritizes evidence review, reproducibility and platform health before additional projects.
