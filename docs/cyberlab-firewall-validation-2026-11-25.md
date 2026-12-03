# Virtual Network Isolation and Firewall Control Validation

**Status:** Scoped lab tests completed November 25, 2026; evidence images not published.

## Environment and method
Windows 11 (192.168.77.10/24) and Kali Linux (192.168.77.20/24) on VirtualBox internal network CyberLab. Windows NAT was disconnected and Kali's external adapter disabled. Both lacked an IPv4 default route. Kali's saved NetworkManager profile was corrected to eth0 and verified after restart. Neither guest reached the single household IPv4 destination tested.

## Results
| Test | Observed result |
|---|---|
| Initial ICMP | Windows reached Kali; reverse direction initially failed |
| Scoped Windows ICMPv4 rule | Four of four Kali echo requests succeeded |
| Temporary Python HTTP service, TCP 8001 | Nmap open; Firefox displayed directory listing |
| Two unrestricted Python firewall rules disabled | Service still listening; Nmap filtered |
| Application, TCP port and lab-address scoped rule | Nmap open |
| Wireshark, permitted TCP connect scan | SYN, SYN-ACK, ACK, then reset from Kali |
| Wireshark, restricted scan | Two SYN packets without Windows response |

## Cleanup and persistence
Stopped the temporary server, removed the temporary HTTP rule, confirmed scoped ICMP remained enabled and broad Python rules stayed disabled after Windows restart. Guest ping still worked. Kali required a forced power-off after becoming unresponsive during shutdown; subsequent startup retained its profile, address and routes. Clipboard restrictions were restored and new snapshots created.

## Boundaries
IPv6 routes were inspected but active IPv6 traffic was not tested. External IPv4 testing covered one destination; USB controllers remained enabled and snapshot restoration was not tested. These results validate specific controls, not universal isolation. Original screenshots and captures remain unpublished pending privacy review.

## References
- [Microsoft New-NetFirewallRule](https://learn.microsoft.com/en-us/powershell/module/netsecurity/new-netfirewallrule)
- [Nmap scanning techniques](https://nmap.org/book/man-port-scanning-techniques.html)
- [Python HTTP server](https://docs.python.org/3/library/http.server.html)

[Earlier network baseline](windows11-kali-cyberlab-validation-2026-11-19.md)
