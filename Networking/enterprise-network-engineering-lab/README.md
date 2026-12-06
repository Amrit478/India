# Enterprise Network Engineering & Automation Lab

A cumulative, **hands-on EVE-NG Community** network engineering portfolio built with **Cisco IOL L2/L3**, **FortiGate VM**, and a local automation workstation. Hardware: **32 GB DDR4 RAM**.

## Start here
1. Read [`docs/START-HERE.md`](docs/START-HERE.md).
2. Build Phase 1 in order: [Lab 61](phases/01-network-foundations/01-ios-navigation-lab-61/README.md) -> [Lab 62](phases/01-network-foundations/02-initial-configuration-lab-62/README.md) -> [Lab 64](phases/01-network-foundations/03-ipv4-subnetting-lab-64/README.md) -> [Lab 1](phases/01-network-foundations/04-vlans-trunking-lab-01/README.md) -> [Lab 2](phases/01-network-foundations/05-inter-vlan-routing-lab-02/README.md).
3. Review [`docs/ip-addressing.md`](docs/ip-addressing.md), [`docs/device-inventory.md`](docs/device-inventory.md), and [`docs/automation-compatibility.md`](docs/automation-compatibility.md).

## Roadmap
- **Phase 1: 01-network-foundations** — Labs: 61, 62, 64, 1, 2; A working HQ LAN, IP plan and reachable management network.
- **Phase 2: 02-switching-resilience** — Labs: 3, 10, 68; Redundant switching and a resilient default gateway.
- **Phase 3: 03-enterprise-routing** — Labs: 4, 5, 6, 65, 66, 67, 11, 12, 72; HQ and branch reachability over multiple routing domains.
- **Phase 4: 04-advanced-wan** — Labs: 13, 14, 15, 16, 17; An ISP and advanced WAN experimental pod.
- **Phase 5: 05-services-security** — Labs: 7, 8, 9, 63, 69, 70, 71, 73; Managed and segmented enterprise services.
- **Phase 6: 06-firewalls-vpn** — Labs: 21, 22, 23, 24, 25, 26, 29, 37; Protected enterprise perimeter and site connectivity.
- **Phase 7: 07-identity-security** — Labs: 27, 28, 30, 31, 32, 33, 34, 35, 36, 38; Optional identity-aware and advanced security pods.
- **Phase 8: 08-network-automation** — Labs: 74, 49, 50, 51, 52, 53, 54, 55; Reproducible, tested network automation framework.
- **Phase 9: 09-ai-operations** — Labs: 20, 56, 57, 58, 59, 60; AI-assisted operational engineering demonstrations.
- **Phase 10: 10-optional-wireless** — Labs: 75; Optional wireless proof of concept.

## Repository principles
- Each lab is a small change to the **same core enterprise architecture**; disruptive features use separate pods.
- Keep configurations, verified output, diagrams, troubleshooting notes and code under version control.
- Never commit passwords, tokens, pre-shared keys, device OS images or licensed software.
- NETCONF, RESTCONF, streaming telemetry and NSO are **not assumed available on IOL**. A compatible IOS XE or sandbox target will be required for hands-on use when an IOL image lacks a feature.
- Cisco ASA/FTD/ISE feature names are curriculum references, **not claims** that FortiGate replaces them exactly.

## Status
- [ ] Phase 1 — Foundations
- [ ] Phase 2 — Resilience
- [ ] Phase 3 — Routing
- [ ] Phase 4 — Advanced WAN
- [ ] Phase 5 — Services and access security
- [ ] Phase 6 — Firewalls and VPNs
- [ ] Phase 7 — Identity and advanced security
- [ ] Phase 8 — Automation
- [ ] Phase 9 — AI and operations
- [ ] Phase 10 — Optional wireless
