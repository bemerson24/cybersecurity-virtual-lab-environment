# Security Onion — Historical PCAP Investigation

**Status:** Offline network-metadata investigation completed December 2, 2026; detection and indexing verification incomplete.

**Academic context:** CBAS 371 — Cybersecurity Foundation, Clark College, Fall 2026 final project. Four privacy-reviewed final-project evidence images published December 11, 2026.

## Environment
Security Onion Import mode in a KVM guest on Linux Mint; two vCPUs, 4 GB RAM and 150 GiB virtual disk. Host had 8 GB RAM and mechanical storage. Installation media was verified, hardware virtualization enabled and a private virtual network configured. SSH replaced an unreliable graphical console. The guest HTTPS certificate fingerprint was compared with the browser-presented fingerprint before accepting a local exception and authenticating.

## Investigation
Browser upload did not produce observable artifacts. Transferred the 1,104-byte historical testmyids.pcap from the Suricata project tracker using SCP and ran the native so-import-pcap utility. It reported completion of Suricata and Zeek processing and identified the original capture date as May 27, 2016.

| Evidence | Observed result |
|---|---|
| Zeek connection | 10.16.1.11:46652 to 82.165.177.154:80; TCP, SF; approximately 0.597 seconds |
| Bytes | 81 originator, 259 responder; no missed bytes |
| Zeek HTTP | GET www.testmyids.com; curl/7.43.0; 200 OK; 39-byte plain-text body |
| Correlation | Matching connection UID and endpoints across connection and HTTP logs |
| Dashboard | Zero historical-query events |
| Suricata EVE | Zero-byte file |
| Detections interface | HTTP 500 |
| Grid health snapshot | 76.5% I/O wait; approximately 32% guest swap utilization |

## Disposition and limitations
The historical training capture was not household traffic. Zeek records support reconstruction of an HTTP transaction, not a compromise finding. No successful Suricata alert or Elasticsearch indexing was independently established. Internal TLS timeouts, detection synchronization errors and incomplete initial Fleet configuration were observed; their exact causal relationship to missing telemetry remains unverified. Empty results are not evidence of an absence of suspicious activity.

## Follow-up acceptance criteria
Assess storage and memory bottlenecks; verify platform health and detection synchronization; repeat a known test capture and independently confirm alert generation, ingestion and console retrieval before claiming end-to-end detection. Final-project evidence is published below; end-to-end detection remains unverified.

## Final-project evidence

- [Security Onion Console access](../evidence/fall-2026/CBAS371/Figure_1_SOC_access.png)
- [Historical PCAP import completion](../evidence/fall-2026/CBAS371/Figure_2_PCAP_import.png)
- [Zeek correlation and zero-byte Suricata EVE output](../evidence/fall-2026/CBAS371/Figure_3_Zeek_and_Suricata.png)
- [Grid resource health](../evidence/fall-2026/CBAS371/Figure_4_Grid_resource_health.png)

[Privacy review and evidence manifest](../evidence/fall-2026/README.md).

## References
- [Security Onion import utility](https://docs.securityonion.net/en/3/main/so-import-pcap/)
- [Historical sample provenance](https://redmine.openinfosecfoundation.org/attachments/1250/testmyids.pcap)
- [Zeek HTTP logs](https://docs.zeek.org/en/current/reference/logs/http.html)
