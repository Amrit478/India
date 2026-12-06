# Phase 1 IP plan (lab-only)

| VLAN | Name | Subnet | Router gateway | Example host |
|---|---|---|---|---|
| 10 | IT | 10.10.10.0/24 | 10.10.10.1 | 10.10.10.11 |
| 20 | HR | 10.10.20.0/24 | 10.10.20.1 | 10.10.20.11 |
| 30 | FINANCE | 10.10.30.0/24 | 10.10.30.1 | 10.10.30.11 |
| 40 | SERVERS | 10.10.40.0/24 | 10.10.40.1 | future |
| 99 | MGMT | 10.10.99.0/24 | 10.10.99.1 | SW1 .11, SW2 .12, Linux .50 |

Router-on-a-stick uses HQ-R1 Ethernet0/0 subinterfaces on VLAN 10/20/30/99. Switch default gateway: 10.10.99.1. Switch IPs: SW1=10.10.99.11, SW2=10.10.99.12. Automation Linux NIC=10.10.99.50/24. Configure the physical NIC on R1 without an IP; enable it with `no shutdown`. Verify VLAN 99 reachability before any SSH automation.
