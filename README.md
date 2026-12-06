# Enterprise Network Engineering Lab

**Cumulative EVE-NG enterprise network project: design, build, automate, observe, verify, expand.**

Corrected master plan: addressing -> one working building -> manual management bootstrap -> automated changes -> host-based observability -> expansion

Your environment | EVE-NG Community | Cisco IOL L2/L3 | FortiGate VM | VMnet8 172.16.64.0/24 | EVE-NG VM 172.16.64.128 | Linux monitoring host with Docker

## Contents

- [Architecture and management network](#1--final-architecture-two-networks-with-different-jobs)
- [M0-M5: First building workflow](#4--step-by-step-first-building-workflow)
- [Expansion strategy](#5--after-building-a-never-add-a-new-site-without-a-new-addressing-and-monitoring-gate)
- [Repository directory guide](#6--repository-where-each-task-belongs)
- [All 63 labs by phase](#9--detailed-curriculum-one-connected-lab-63-milestones)
- [Day-one worksheets and Git workflow](#10--day-one-execution-sheet-m0-and-building-a-acceptance)

# What changes in this revision

The first building is NOT considered complete simply because VLANs and inter-VLAN routing work. It becomes the reusable enterprise foundation only after management SSH is reachable from your automation host, a small controlled automation task succeeds, and a Cisco test log is visible in your existing observability system. Only then do we add more buildings, routing protocols, firewalls and services.

The management/automation network (VMnet8) is distinct from the internal enterprise VLAN/subnet plan. 172.16.64.128 is the EVE-NG virtual machine address; it is not automatically the Linux observability collector address. Confirm the Linux host address separately before setting any logging destination.

# 1 | Final architecture: two networks with different jobs

| Network                 | Addressing                               | Purpose                                                                                                  |
|-------------------------|------------------------------------------|----------------------------------------------------------------------------------------------------------|
| Lab management / VMnet8 | 172.16.64.0/24, mask 255.255.255.0       | SSH and automation access from Linux host to EVE-NG device management interfaces; collector reachability |
| EVE-NG VM               | 172.16.64.128 (given)                    | EVE-NG management UI/VM endpoint; NOT a device or syslog collector by default                            |
| Enterprise data network | Example 10.64.0.0/16 (to validate)       | Private routed company traffic: department VLANs, buildings, branches and transit links                  |
| Enterprise IPv6 plan    | Example 2001:db8:1200::/48 for docs only | Reserve dual-stack /64s in the design; IPv6 activation tested as a later milestone                       |

Keep 172.16.64.0/24 out of the proposed enterprise VLAN subnet allocation. Before choosing 10.64.0.0/16, check it does not conflict with live EVE-NG devices or existing 10.10.x.x monitoring targets. Avoid renumbering the currently monitored devices until a deliberate migration is planned.

# 2 | The network path you are actually building

> Linux host (automation + /opt/monitoring Docker)  
> | VMnet8 / 172.16.64.0/24 (management transport)  
> |  
> EVE-NG VM 172.16.64.128 -- EVE Cloud/pnet management bridge\*  
> | (verify bridge/NAT reachability)  
> +-- HQ-SW1 management IP, SSH + syslog source  
> +-- HQ-R1 management IP, SSH + syslog source  
> |  
> +-- Building A internal VLANs (10.64.x.x example)  
> IT | HR | Finance | Servers | Mgmt VLAN  
>   
> \*Cloud/pnet interface and upstream VMnet8 bridging vary by EVE setup.

The host must be able to reach each device management address. EVE-NG 172.16.64.128 being reachable does not by itself prove the IOL nodes are reachable. Use a compatible EVE management/Cloud network, verify L2/L3 connectivity, and prevent DHCP/IP conflicts. For IOL L2 management typically uses an SVI and management default gateway; for IOL L3 use a supported management interface/path. The exact ports and IOS commands depend on your images.

# 3 | Milestones: what to do, why, proof, and what comes next

| Gate                 | Build / study                                                                         | Must prove before advancing                                                                  |
|----------------------|---------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------|
| M0 - design          | Reserve site/VLAN IPv4 and IPv6 prefixes; map VMnet8 management separately            | Address plan has no overlaps; device and collector addresses identified                      |
| M1 - first building  | HQ-R1, HQ-SW1, second switch and clients as needed; manual VLANs and gateways         | Building A same-VLAN and inter-VLAN IPv4 tests pass                                          |
| M2 - bootstrap       | Manually set hostname, management IP/mask/gateway as applicable, local login, SSH     | Linux host can SSH into target device; console recovery path works                           |
| M3 - automation      | YAML inventory -> Jinja2 render -> Python/Netmiko backup and low-risk change        | Precheck, safe dry run, applied change and postcheck all pass                                |
| M4 - observability   | Configure Cisco syslog destination toward Linux collector; enable verified monitoring | New identifiable event arrives in Alloy/Loki or Grafana; target checks interpreted correctly |
| M5 - freeze baseline | Export EVE topology and sanitized device configs; document and commit                 | Building A is working, automated, monitored, reproducible                                    |
| M6+ - expansion      | Introduce resilience, Building B, OSPF/branches, security, BGP, etc.                  | Earlier checks still pass after each additive lab                                            |

# 4 | Step-by-step first-building workflow

## M0 - Plan address allocation before touching devices

1. Choose and document the building/department requirements and device names: HQ-R1, HQ-SW1, HQ-SW2, test PCs.

2. Define a separate VMnet8 management inventory: EVE-NG VM 172.16.64.128/24; find the actual Linux host VMnet8 address; reserve device addresses within 172.16.64.0/24 only if bridge/routing design supports it.

3. Reserve Building A IPv4 VLAN subnets from your selected RFC1918 block, plus /64 IPv6 prefixes. IPv6 remains part of the design even when initially configuring IPv4 only.

4. Define each VLAN ID, subnet, default gateway, DHCP/static method and reason for existence. Validate there is no overlap with VMnet8 or existing monitored targets.

5. Write the approved plan in docs/ip-addressing.md and update docs/device-inventory.md; call this M0 complete only after confirming addressing calculations.

Example only: Building A 10.64.0.0/20, VLAN 10 IT 10.64.1.0/24, VLAN 20 HR 10.64.2.0/24, VLAN 30 Finance 10.64.3.0/24, VLAN 99 management 10.64.9.0/24. These internal prefixes must not be confused with VMnet8 management addresses.

## M1 - Build one functioning Building A LAN

1. Create the smallest EVE-NG topology needed: IOL L3 router, one or two IOL L2 switches and VPCS hosts. Record actual interfaces as they appear in EVE.

2. Configure VLANs 10/20/30 and trunks manually as the learning exercise. Give hosts static addresses from your M0 plan.

3. Verify hosts within one VLAN communicate over the trunk, while different VLANs do not route yet.

4. Configure router-on-a-stick or supported L3 gateway interfaces for inter-VLAN routing. Give each host the documented default gateway.

5. Verify pings to gateway, inter-VLAN connectivity, MAC/ARP tables and show ip route. Explain packet path before proceeding.

6. Capture sanitized configs and show-command evidence; save an EVE-NG baseline.

For management reachability, a dedicated management connection or VLAN may be used, but do not accidentally bridge the private enterprise traffic into VMnet8. The management design must be deliberate.

## M2 - Manually configure only bootstrap essentials

1. On each device console, set hostname and a local administrator account; configure appropriate password/secret policy and SSH keys/settings supported by the image.

2. Configure the device management IP, mask, and gateway/route appropriate to the actual interface and EVE Cloud topology. Use unused VMnet8 addresses only after checking VMnet8 DHCP range and reservations.

3. Restrict SSH to your lab management network and keep console access for recovery. Never place plaintext device credentials in Git-tracked YAML.

4. From Linux, test host-to-device ICMP (where allowed) and an actual SSH login to each IOL device. Verify you can run a read-only show command remotely.

5. Only when this works do you stop making routine configurations manually. Subsequent VLAN, interface, routing and service changes can be candidates for automation.

Minimum manual baseline: hostname + management address/reachability + local login credentials + SSH. Continue manual work only when necessary for recovery or when specifically learning a protocol.

## M3 - Build the first safe automation pipeline

1. Populate automation/inventory/devices.yaml with device IDs, roles, management addresses and ports; load secrets through environment variables or a local ignored secrets file.

2. Represent small desired settings (for example a test VLAN description) in YAML and render a Cisco configuration with Jinja2. Inspect output carefully.

3. Run offline validation and a dry run that makes no device changes. Distinguish this from a true device-state diff; the latter requires fetching current config.

4. Use Python/Netmiko for read-only show commands and to save a secure pre-change backup outside public Git.

5. Apply only a small reversible change to a single test device after confirming console access. Verify exact desired config and unchanged baseline connectivity.

6. Record success; if failure occurs, use a pre-tested reversal/restore procedure and reverify. IOS config merge is not automatically a complete rollback.

## M4 - Add observability now, not at the end

1. Find the Linux collector address on VMnet8 with ip -4 addr and ip route. Do not use EVE-NG 172.16.64.128 as the log destination unless that address really hosts a collector.

2. Confirm /opt/monitoring Compose project monitoring is running and the existing Alloy syslog listener is published; current observed setup includes UDP 514 mapped to container UDP 1514.

3. Verify network path from the Cisco management interface to the Linux collector IP/UDP port 514, including any firewall/NAT/security rules.

4. Use your existing observability/device-logging/main.py, vars.yaml and cisco_logging.j2 as a reference; adapt templates after checking supported IOS syntax and sanitizing secrets.

5. Deploy only needed syslog settings via your already tested automation pipeline. Choose an identifiable low-risk event on the Cisco node.

6. Verify the event is present end-to-end: Cisco -> UDP collector -> Alloy -> Loki -> Grafana query. Record device name, time and a sample sanitized log; do not mistake container uptime for log-delivery proof.

7. Optional: confirm Prometheus Blackbox reachability and SNMP exporter behavior separately. A Prometheus blackbox scrape UP does not imply probe_success=1.

Your existing /opt/monitoring deployment should remain the live runtime; GitHub Networking/observability/stack stores the version-controlled copy. Do not restart or recreate the eight working containers just to connect a new IOL device.

## M5 - Approve the first-building baseline

- IPv4/IPv6 plan completed and saved, with VMnet8 separated from enterprise data prefixes.

- Building A VLAN and inter-VLAN functionality verified.

- Each device has working management SSH from the Linux host.

- One YAML/Jinja2/Python configuration workflow executed and tested.

- At least one new Cisco log event reached your observability system and can be found again.

- EVE topology and sanitized configurations are saved; private keys/passwords are not committed.

- Git status clean after a dedicated milestone commit; no unrelated Docker config changes.

# 5 | After Building A: never add a new site without a new addressing and monitoring gate

| Expansion                | First design task                               | New technology                       | Monitoring/automation test               |
|--------------------------|-------------------------------------------------|--------------------------------------|------------------------------------------|
| Resilience in Building A | Document gateway and link failure paths         | RSTP, EtherChannel, HSRP             | Fail a link; record alerts and recovery  |
| Building B               | Reserve separate IPv4 subnet/VLAN and IPv6 /64s | Building-to-building L3 connectivity | Automate new switches; syslog arrives    |
| Branch 1                 | Reserve branch block and WAN transit prefix     | Static then OSPF routing             | Automate router and monitor reachability |
| Branch 2 / extra domain  | Reserve further non-overlapping prefixes        | Multi-area OSPF/EIGRP pod            | Verify routing and monitoring            |
| ISP / BGP                | Reserve provider, loopback and transit ranges   | BGP and advanced WAN labs            | Monitor neighbor state and links         |
| Security edge            | Reserve FortiGate zones and interfaces          | NAT, policies, VPN                   | Forward and verify FortiGate logs        |
| Automation / AI          | Reuse stable inventory and telemetry            | Ansible, APIs, analytics             | Validate change/drift/alerts             |

Before every lab: read last tested baseline -> understand the next topic -> extend IP/IPv6/site plan -> add minimum nodes -> render/dry-run/backup -> deploy -> verify data traffic and telemetry -> record troubleshooting -> Git commit.

# 6 | Repository: where each task belongs

> India/Networking/  
> observability/  
> stack/ \# Git-tracked Prometheus/Alloy/Docker configs  
> device-logging/ \# existing main.py, vars.yaml, cisco_logging.j2  
> device-deploy/ \# existing deployment automation  
> docs/  
> enterprise-network-engineering-lab/  
> docs/ \# enterprise IP/IPv6 plan + inventory + architecture  
> phases/ \# each curriculum lab README/verification/troubleshooting  
> topology/eve-ng/ \# versioned EVE topology (no licensed images)  
> automation/inventory/ \# device data YAML, no secrets  
> automation/templates/ \# Jinja2  
> automation/python/ \# SSH, backups, rendering, validation  
> automation/tests/ \# repeatable test scripts

Keep one GitHub repository. Your EVE project is a separate folder from observability, but they are integrated through management IPs and monitoring targets. The full live monitoring stack remains under /opt/monitoring.

# 7 | Curriculum positioning: unchanged coverage, improved sequence

| When                             | Relevant original labs                          | How they build on the baseline                                   |
|----------------------------------|-------------------------------------------------|------------------------------------------------------------------|
| Plan/design                      | 64 + addressing part of 9                       | IPv4/IPv6 allocations before devices                             |
| First building LAN               | 61, 62, 1, 2                                    | Working campus + SSH bootstrap                                   |
| Automation/monitoring checkpoint | 74 / 51 early basics + 63 early logging         | Python + Jinja2 + YAML and verified logs; advanced content later |
| Switching resilience             | 3, 10, 68                                       | More connections without losing existing behavior                |
| Enterprise routing               | 4, 5, 6, 65, 66, 67, 11, 12, 72                 | Additional buildings and branches                                |
| Advanced WAN                     | 13, 14, 15, 16, 17                              | BGP, route control and optional provider pods                    |
| Network services/security        | 7, 8, 9 remainder, 63 remainder, 69, 70, 71, 73 | DHCP, IPv6 activation, SNMP/ACL/hardening                        |
| Firewalls/VPN + identity         | 21-38 excluding already assigned topics         | FortiGate plus optional vendor-specific pods                     |
| Advanced automation/operations   | 49-55, 20, 56-60                                | NETCONF etc where platform supports; AIOps                       |
| Optional wireless                | 75                                              | Only with compatible WLC/AP platform                             |

Exclude dedicated SD-WAN and Catalyst Center/SD-Access labs 18, 19 and 39-48. A few advanced lessons are not supported by ordinary IOL images and may require IOS XE or vendor labs. IPv6 addressing is planned in M0; activating full dual-stack forwarding comes when the lab routing path supports it.

# 8 | Your immediate next action

First check the IP plan and VMnet8 inventory: identify the Linux host address (not just the EVE-NG VM at .128), identify which EVE Cloud/pnet path reaches VMnet8, and reserve available IOL management addresses. Then complete the Building A VLAN and gateway lab; manual SSH bootstrap follows. Treat the first building as complete only after Python automation and a new Cisco log are verified in Grafana/Loki.

# 9 | Detailed curriculum: one connected lab, 63 milestones

This expanded index uses the source lab numbers and topic descriptions. It reorganizes the included content by the order that the enterprise network needs it, rather than treating every numbered lab as an unrelated topology. For each lab, study its source lessons, make only the indicated network change, validate the whole network, and record evidence.

Scope: 75 source labs; 12 dedicated SD-WAN / Catalyst Center / SD-Access labs excluded (18, 19 and 39-48); 63 retained. Lab 75 is kept as an optional extension. A few multi-topic labs are initially introduced early and revisited at greater depth later.

## Standard workflow you repeat for every lab

1. PREVIOUS BASELINE: Read the previous milestone README and confirm its verification checks still pass.

2. DESIGN FIRST: Decide the new site, VLAN, address/prefix, interface and routing/service changes. Update the IPv4 and IPv6 plan before adding nodes.

3. LEARN: Study the original lab topics and explain what problem the technology solves in this enterprise.

4. LAB CHANGE: Add the minimum nodes and links required; manually bootstrap only new device hostname, management IP and SSH access.

5. AUTOMATION: Update YAML inventory and Jinja2 templates, render configurations and run non-destructive dry-run/prechecks; back up before approved deployments.

6. VERIFY: Test specific technology and also the old Building A and VMnet8 SSH paths. Verify syslog/metrics where applicable.

7. RECOVERY: Prove a controlled backout for changes that could break connectivity. Do not assume IOS merge is a full restore.

8. GITHUB: Save sanitized configs, screenshots, topology export, verification.md and troubleshooting.md. Commit only when the milestone passes.

# Phase 1 | Building A + first operational baseline

Original lab numbers: 64, 9, 61, 62, 1, 2, 74, 51, 63

How this phase grows the enterprise: Study subnetting and plan IPv6 first; introduce basic Python and logging as early checkpoints. Labs 9, 51 and 63 are revisited later for their advanced lessons.

Phase exit gate: One building works, is remotely managed over VMnet8, receives a safe automation change and sends a verified Cisco syslog event into Alloy/Loki.

## Lab 64: IPv4 Subnetting Lab

Source topics: Subnetting practice, VLSM, address assignment

- Network growth task: Calculate host counts, network/broadcast/gateway addresses, VLSM boundaries, and reserve a non-overlapping Building A + future-building IPv4 plan.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 9: IPv6 Fundamentals

Source topics: IPv6 addressing, SLAAC, OSPFv3, dual-stack

- Network growth task: Reserve unique IPv6 /64 prefixes for each planned VLAN and site. Later activate dual-stack forwarding, SLAAC and OSPFv3 where supported.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 61: IOS Navigation & Basic Commands

Source topics: CLI modes, help system, show commands, config save

- Network growth task: Inspect IOL CLI, interfaces, existing settings, configuration modes and save behavior; document the exact running images.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 62: Router & Switch Initial Configuration

Source topics: Hostname, passwords, banners, SSH, console security

- Network growth task: Bootstrap hostnames, local credentials, management addresses and SSH by console. Test Linux-to-IOL management reachability.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 1: VLANs & Trunking

Source topics: Create VLANs, assign access ports, configure 802.1Q trunks

- Network growth task: Create Building A IT/HR/Finance VLANs, access ports and dot1q switch trunks; prove isolation.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 2: Inter-VLAN Routing

Source topics: Router-on-a-stick, SVIs, Layer 3 switching

- Network growth task: Introduce router-on-a-stick or supported routed SVIs, assign VLAN gateways and trace packets between departments.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 74: Network Automation Basics

Source topics: REST APIs, JSON, Python basics, automation concepts

- Network growth task: Learn JSON/YAML basics, Python environment and REST concepts; keep automation read-only while testing connections.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 51: Python for Network Management

Source topics: Python Netmiko, pyATS, REST APIs, device management

- Network growth task: Use Netmiko for a first read-only show command, backup and a small reversible configuration change.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 63: Device Management & Monitoring

Source topics: CDP/LLDP, syslog, NTP, SNMP, config backup

- Network growth task: Start Cisco syslog to host /opt/monitoring Alloy and verify a new event in Loki/Grafana; SNMP/NTP/CDP/LLDP remain later extensions.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Phase exit checklist

- [ ] All previous Building A verification tests still pass.

- [ ] No unapproved address overlap or lost SSH management access.

- [ ] Monitoring results and any exceptions are recorded.

- [ ] A safe recovery method for changed configuration has been tested or documented.

- [ ] Commit is complete; phase status reflects observed results, not planned features.

- [ ] Stop before expanding: manually bootstrapped management, Python backup/change, verified syslog in Loki, approved Building A baseline.

# Phase 2 | Switching resilience

Original lab numbers: 3, 10, 68

How this phase grows the enterprise: Add secondary gateways and links in the same Building A, not a detached topology.

Phase exit gate: Loss of a planned link or gateway is survived and observed; revert test failure and preserve the clean baseline.

## Lab 3: EtherChannel & Spanning Tree

Source topics: LACP, PAgP, RSTP, PortFast, BPDU Guard

- Network growth task: Add redundant switch uplinks and EtherChannel; measure RSTP/PortFast/BPDU Guard behavior.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 10: FHRP & Network Services

Source topics: HSRP, VRRP, NTP, DHCP snooping, IP SLA

- Network growth task: Add time/reliability services and initial redundant gateway scenarios; complete optional DHCP snooping/IP SLA portions later.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 68: HSRP — Gateway Redundancy

Source topics: HSRP config, priority, preemption, tracking

- Network growth task: Configure active/standby gateway and fail over deliberately, documenting state, priority and recovery.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Phase exit checklist

- [ ] All previous Building A verification tests still pass.

- [ ] No unapproved address overlap or lost SSH management access.

- [ ] Monitoring results and any exceptions are recorded.

- [ ] A safe recovery method for changed configuration has been tested or documented.

- [ ] Commit is complete; phase status reflects observed results, not planned features.

- [ ] Baseline must still pass after shutting down an uplink or gateway. Monitoring must capture the event.

# Phase 3 | Buildings and routed branch expansion

Original lab numbers: 4, 5, 6, 65, 66, 67, 11, 12, 72

How this phase grows the enterprise: Reserve Building B and Branch 1 IPv4/IPv6 prefixes before creating routed links; use separate EIGRP testing domain.

Phase exit gate: Inter-building and branch routing is verified, monitored and troubleshootable.

## Lab 4: Static Routing & IP SLA

Source topics: Static routes, floating static, IP SLA tracking

- Network growth task: Add a second routed section or branch transit and demonstrate primary versus floating routes and tracked failover.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 5: OSPF Single Area

Source topics: OSPFv2 single area, DR/BDR, cost, neighbor states

- Network growth task: Run OSPF Area 0 across Building A/B routed devices and verify neighbors and route propagation.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 6: Multi-Area OSPF

Source topics: Multi-area OSPF, ABR, summarization, stub areas

- Network growth task: Create a branch OSPF area and document ABR, summaries and area boundaries.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 65: OSPF Troubleshooting

Source topics: OSPF troubleshooting: neighbor, MTU, area, auth issues

- Network growth task: Inject and repair MTU/area/auth/timer neighbor problems on an isolated test link.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 66: EIGRP Configuration

Source topics: EIGRP classic/named mode, metrics, variance, stub

- Network growth task: Add EIGRP in an isolated domain or pod; study network statement, metric and neighbor tables.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 67: Dynamic Routing Troubleshooting

Source topics: Routing protocol comparison, debug, redistribution

- Network growth task: Diagnose route selection/redistribution differences and restore expected path in test segments.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 11: Advanced OSPF

Source topics: LSA types, stub/NSSA, filtering, virtual links, BFD

- Network growth task: Analyze LSAs, stub/NSSA, filtering and optional BFD in a separate advanced OSPF scenario.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 12: EIGRP Mastery

Source topics: Named mode, variance, stub, leak-maps, SHA auth

- Network growth task: Explore named EIGRP, variance, stubs and authentication only where supported.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 72: Network Troubleshooting Methodology

Source topics: OSI-based troubleshooting, structured methodology

- Network growth task: Record a structured fault ticket with symptoms, hypotheses, validation and resolution.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Phase exit checklist

- [ ] All previous Building A verification tests still pass.

- [ ] No unapproved address overlap or lost SSH management access.

- [ ] Monitoring results and any exceptions are recorded.

- [ ] A safe recovery method for changed configuration has been tested or documented.

- [ ] Commit is complete; phase status reflects observed results, not planned features.

- [ ] Each new site has planned IP/IPv6 allocation, documented transit, healthy route path and logging.

# Phase 4 | BGP and provider WAN

Original lab numbers: 13, 14, 15, 16, 17

How this phase grows the enterprise: Keep enterprise IGP stable while adding ISP/BGP and optional DMVPN/MPLS experiment pods.

Phase exit gate: Routes and policies have expected next hops and controlled failure behavior; advanced feature support is checked.

## Lab 13: BGP Fundamentals

Source topics: eBGP, iBGP, route reflectors, network command, filtering

- Network growth task: Connect to simulated ISP router(s) and establish eBGP then optional iBGP.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 14: BGP Path Selection

Source topics: Weight, local-pref, AS-path, MED, communities

- Network growth task: Alter BGP policy with local preference, MED, AS path, communities and compare best path.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 15: Route Redistribution

Source topics: Mutual redistribution, route-maps, tagging, loop prevention

- Network growth task: Use a boundary between IGP domains to safely trial redistribution, tagging and loop prevention.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 16: DMVPN & IPsec

Source topics: DMVPN phases, NHRP, mGRE, IPsec, spoke-to-spoke

- Network growth task: Create optional DMVPN/NHRP/IPsec hub-and-spoke pod if supported, without breaking core routing.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 17: MPLS VPN

Source topics: MPLS, LDP, VRFs, MP-BGP, PE-CE routing

- Network growth task: Build an optional VRF/MPLS provider pod, verifying PE/CE separation and route import/export.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Phase exit checklist

- [ ] All previous Building A verification tests still pass.

- [ ] No unapproved address overlap or lost SSH management access.

- [ ] Monitoring results and any exceptions are recorded.

- [ ] A safe recovery method for changed configuration has been tested or documented.

- [ ] Commit is complete; phase status reflects observed results, not planned features.

- [ ] No new BGP/WAN experiment should alter production-like internal routes unexpectedly.

# Phase 5 | Enterprise services and device security

Original lab numbers: 7, 8, 69, 70, 71, 73

How this phase grows the enterprise: Finish the services, ACL, DAI and hardening portions of curriculum; revisit IPv6 and SNMP from early foundation.

Phase exit gate: New services and security restrictions work without breaking SSH, monitoring or critical business paths.

## Lab 7: DHCP, NAT & PAT

Source topics: DHCP server/relay, static NAT, dynamic NAT, PAT

- Network growth task: Add DHCP scopes/relay and an internet-facing NAT/PAT exercise at a suitable controlled edge.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 8: ACLs & Port Security

Source topics: Standard/extended ACLs, VLAN ACLs, port security

- Network growth task: Apply VLAN access and port protection while preserving management and monitoring reachability.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 69: Standard Access Control Lists

Source topics: Standard ACLs, wildcard masks, placement, implicit deny

- Network growth task: Practice standard ACL placement and test exactly which source networks are denied.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 70: Extended Access Control Lists

Source topics: Extended ACLs, protocol/port filtering, placement

- Network growth task: Practice extended protocol/port filtering and document policy acceptance/rejection tests.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 71: Device Security Hardening

Source topics: AAA, SSH-only, VTY ACLs, login block-for, hardening

- Network growth task: Harden CLI management, authentication and VTY restrictions; preserve recovery console.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 73: DHCP Snooping & DAI

Source topics: DHCP snooping, trusted ports, DAI, ARP inspection

- Network growth task: Test snooping trust boundaries and dynamic ARP inspection on supported switching image.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Phase exit checklist

- [ ] All previous Building A verification tests still pass.

- [ ] No unapproved address overlap or lost SSH management access.

- [ ] Monitoring results and any exceptions are recorded.

- [ ] A safe recovery method for changed configuration has been tested or documented.

- [ ] Commit is complete; phase status reflects observed results, not planned features.

- [ ] DHCP, ACL and security changes must not break management SSH or observability.

# Phase 6 | FortiGate and VPN

Original lab numbers: 21, 22, 23, 24, 25, 26, 29, 37

How this phase grows the enterprise: Adapt ASA-only labs into FortiGate conceptual equivalents. Do not label FortiOS results as ASA/FTD configuration.

Phase exit gate: Protected zones, NAT and a supported VPN scenario pass tests with firewall log evidence.

## Lab 21: ASA Firewall Basics

Source topics: ASA interfaces, security levels, basic ACLs, routing, ASDM

- Network growth task: Study firewall zones, interfaces and rule processing using FortiGate rather than ASA syntax.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 22: ASA NAT

Source topics: Static NAT, dynamic NAT, PAT, policy NAT, NAT exemption

- Network growth task: Implement FortiGate SNAT/DNAT/VIP examples and validate return path.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 23: ASA Access Control & Inspection

Source topics: MPF, application inspection, URL filtering, threat detection

- Network growth task: Inspect firewall policies, logging and any licensed application security features available.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 24: Site-to-Site IPsec VPN

Source topics: IKEv1, crypto maps, PSK, PKI, GRE over IPsec

- Network growth task: Connect simulated branch through site-to-site IPsec and test encrypt/decrypt counters.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 25: AnyConnect SSL VPN

Source topics: AnyConnect, SSL/DTLS, connection profiles, split tunneling

- Network growth task: Evaluate supported FortiGate remote-access solution and confirm client access policy.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 26: DMVPN & FlexVPN

Source topics: DMVPN, FlexVPN, IKEv2, GETVPN, VPN HA

- Network growth task: Compare DMVPN/FlexVPN and FortiGate IPsec design, using Cisco-compatible optional pod for protocol-specific features.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 29: TACACS+ & AAA

Source topics: TACACS+, AAA on IOS/ASA, command authorization, accounting

- Network growth task: Add TACACS+/RADIUS-based administrative AAA if a suitable server and device feature are present.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 37: VPN Technology Comparison

Source topics: VPN comparison, migration from DMVPN to SD-WAN

- Network growth task: Document VPN trade-offs, availability and failure testing; omit SD-WAN migration exercises.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Phase exit checklist

- [ ] All previous Building A verification tests still pass.

- [ ] No unapproved address overlap or lost SSH management access.

- [ ] Monitoring results and any exceptions are recorded.

- [ ] A safe recovery method for changed configuration has been tested or documented.

- [ ] Commit is complete; phase status reflects observed results, not planned features.

- [ ] Traffic policy, NAT, VPN and firewall log proofs must agree.

# Phase 7 | Identity and advanced security

Original lab numbers: 27, 28, 30, 31, 32, 33, 34, 35, 36, 38

How this phase grows the enterprise: Use dedicated optional appliances/sandboxes for ISE/FTD/ESA and document conceptual comparisons where unavailable.

Phase exit gate: Identity/security scenarios have documented assumptions, tested supported controls and monitoring evidence.

## Lab 27: ISE & 802.1X

Source topics: ISE setup, 802.1X, MAB, VLAN assignment, DACLs

- Network growth task: Use a supported 802.1X/RADIUS environment; map VLAN assignment and authorization decisions.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 28: ISE Advanced

Source topics: BYOD, guest portals, posture, profiling, TrustSec

- Network growth task: Explore guest/BYOD/TrustSec concepts via optional compatible identity sandbox.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 30: Email & Web Security

Source topics: ESA mail filtering, WSA web proxy, WCCP, URL filtering

- Network growth task: Compare web/email security controls and implement applicable FortiGate inspection features.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 31: Secure Firewall — FTD Architecture

Source topics: FTD architecture, deployment modes, FMC management

- Network growth task: Document Cisco FTD/FMC architecture conceptually or in optional appliance lab; contrast FortiGate.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 32: FTD Access Control & IPS

Source topics: Access control policies, IPS, file/malware, SSL decrypt

- Network growth task: Implement equivalent supported IPS and firewall enforcement; keep FTD-specific concepts separate.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 33: Secure Firewall Zero Trust Access

Source topics: Zero Trust Access, ZTNA, SAML, identity-based policies

- Network growth task: Study identity and zero-trust policy flows using supported environment and verified test users.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 34: ISE Deployment — Planning to Production

Source topics: ISE deployment planning, sizing, HA, node roles

- Network growth task: Document planning, HA and roles of identity services, not an imaginary installed ISE cluster.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 35: ISE Posture & Compliance

Source topics: Posture assessment, compliance, remediation, Duo MFA

- Network growth task: Document posture decision logic and optional enforcement tests with supported infrastructure.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 36: 802.1X Troubleshooting Deep Dive

Source topics: 802.1X troubleshooting, RADIUS debug, EAP analysis

- Network growth task: Use auth event traces to troubleshoot EAP/RADIUS and VLAN authorization on supported devices.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 38: AIOps for Network Security

Source topics: AIOps for firewall, anomaly detection, AI-driven security

- Network growth task: Feed firewall/security logs into monitoring and test simple anomaly detection.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Phase exit checklist

- [ ] All previous Building A verification tests still pass.

- [ ] No unapproved address overlap or lost SSH management access.

- [ ] Monitoring results and any exceptions are recorded.

- [ ] A safe recovery method for changed configuration has been tested or documented.

- [ ] Commit is complete; phase status reflects observed results, not planned features.

- [ ] Mark unsupported identity or security labs as concept/sandbox, not falsely deployed.

# Phase 8 | Advanced automation

Original lab numbers: 49, 50, 52, 53, 54, 55

How this phase grows the enterprise: Expand earlier basic YAML/Jinja2/Netmiko into Ansible, YANG, NETCONF/RESTCONF, automation tests and change control.

Phase exit gate: Repeatable, reversible deployments with validation; optional API labs use compatible platforms.

## Lab 49: NETCONF & RESTCONF

Source topics: NETCONF, RESTCONF, YANG models, programmatic config

- Network growth task: Use NETCONF/RESTCONF/YANG in compatible IOS XE/other sandbox; ordinary IOL may lack support.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 50: Ansible for Network Automation

Source topics: Ansible playbooks, IOS/NXOS modules, roles, inventory

- Network growth task: Write Ansible inventories/playbooks, first check mode/read-only then controlled changes.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 52: YANG Models & Telemetry

Source topics: YANG models, MDT, streaming telemetry, gRPC

- Network growth task: Study YANG data models, collector design and supported streaming telemetry.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 53: Terraform for Cisco Networks

Source topics: Terraform IaC, Cisco providers, state management

- Network growth task: Use Terraform on supported Cisco/Fortinet API providers in an isolated test environment.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 54: gRPC, gNMI & Modern Protocols

Source topics: gRPC, gNMI, gNOI, streaming, modern automation

- Network growth task: Experiment with gRPC/gNMI and subscribe to streams where compatible virtual images exist.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 55: NSO & Change Management

Source topics: Cisco NSO, change management, service orchestration

- Network growth task: Study NSO orchestration and service rollback/change management in an optional licensed environment.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Phase exit checklist

- [ ] All previous Building A verification tests still pass.

- [ ] No unapproved address overlap or lost SSH management access.

- [ ] Monitoring results and any exceptions are recorded.

- [ ] A safe recovery method for changed configuration has been tested or documented.

- [ ] Commit is complete; phase status reflects observed results, not planned features.

- [ ] Deployment is reproducible, prechecked and recoverable, with credentials stored outside Git.

# Phase 9 | QoS, AI and operations

Original lab numbers: 20, 56, 57, 58, 59, 60

How this phase grows the enterprise: Use the events and metrics accumulated in the real lab to build analytics and evaluate AI assistance.

Phase exit gate: An operational dashboard and reproducible anomaly/change tests demonstrate the entire network.

## Lab 20: QoS & Network Automation

Source topics: MQC, policing, shaping, LLQ, Python, Netmiko, EEM

- Network growth task: Apply QoS classifiers/policies or EEM where the IOS image supports them; gather counters.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 56: AI/ML Fundamentals for Network Engineers

Source topics: AI/ML concepts, supervised/unsupervised, neural networks

- Network growth task: Build a small dataset from collected network metrics/logs and explain ML task types.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 57: AIOps — Real Use Cases

Source topics: AIOps real use cases, anomaly detection, RCA, forecasting

- Network growth task: Create a documented anomaly alert from a controlled device/link event.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 58: LLMs & Generative AI for Networks

Source topics: LLMs for networking, ChatGPT/Claude, config generation

- Network growth task: Use LLM assistance for interpreting sanitized logs/configs; manually verify suggestions.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 59: Infrastructure as Code with AI

Source topics: AI-powered IaC, self-healing, drift detection

- Network growth task: Compare desired YAML source of truth with running config and flag drift.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Lab 60: AI-Driven Network Security

Source topics: AI security, threat detection, ETA, security automation

- Network growth task: Correlate logs and network behavior to analyze a simulated security incident.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Phase exit checklist

- [ ] All previous Building A verification tests still pass.

- [ ] No unapproved address overlap or lost SSH management access.

- [ ] Monitoring results and any exceptions are recorded.

- [ ] A safe recovery method for changed configuration has been tested or documented.

- [ ] Commit is complete; phase status reflects observed results, not planned features.

- [ ] Events/metrics can be traced back to a tested network change.

# Phase 10 | Optional wireless extension

Original lab numbers: 75

How this phase grows the enterprise: Wireless is optional and requires a supported controller/AP or different lab environment.

Phase exit gate: Wireless path is documented and validated if suitable equipment is available.

## Lab 75: Wireless Configuration Basics

Source topics: WLC config, WLAN creation, WPA2/WPA3, AP association

- Network growth task: Add optional WLAN/controller if supported and monitor wireless authentication/connectivity.

- Before starting: review existing addressing, VLAN/site allocations, verified management SSH and previous stable baseline; add any new addresses to docs first.

- Validation and evidence: record the relevant show commands/pings or service requests, test one expected success and one negative/failure case, and record actual rather than assumed results.

- Automation and monitoring: update YAML data if devices/subnets change; use Jinja2 and Python only after safe prechecks; confirm that existing logs/monitoring are preserved.

- GitHub handoff: update this lab README, verification.md, troubleshooting.md, sanitized configs, screenshots and topology snapshot before advancing.

## Phase exit checklist

- [ ] All previous Building A verification tests still pass.

- [ ] No unapproved address overlap or lost SSH management access.

- [ ] Monitoring results and any exceptions are recorded.

- [ ] A safe recovery method for changed configuration has been tested or documented.

- [ ] Commit is complete; phase status reflects observed results, not planned features.

- [ ] Optional; keep wireless scoped to available controller/AP capability.

# 10 | Day-one execution sheet: M0 and Building A acceptance

The first milestone is not 63 fully built labs. It is a small company network with known addresses, management access, automation, and verified syslog. Use the worksheets below before adding new buildings.

## Address plan worksheet

| Site / zone           | VLAN | IPv4 prefix / gateway       | IPv6 /64 (reserved)   | Status                 |
|-----------------------|------|-----------------------------|-----------------------|------------------------|
| Building A IT         | 10   | 10.64.1.0/24 / .1           | 2001:db8:1200:10::/64 | PROPOSED               |
| Building A HR         | 20   | 10.64.2.0/24 / .1           | 2001:db8:1200:20::/64 | PROPOSED               |
| Building A Finance    | 30   | 10.64.3.0/24 / .1           | 2001:db8:1200:30::/64 | PROPOSED               |
| Building A servers    | 40   | 10.64.4.0/24 / .1           | 2001:db8:1200:40::/64 | PROPOSED               |
| Building A local mgmt | 99   | 10.64.9.0/24 / .1           | 2001:db8:1200:99::/64 | PROPOSED               |
| VMnet8 transport      | \-   | 172.16.64.0/24; EVE VM .128 | not allocated         | EXISTING / VERIFY HOST |

2001:db8::/32 is documentation-only IPv6 space. It is suitable for an isolated explanatory lab, but not a globally routed production prefix; choose proper ULA or legitimately allocated IPv6 space for an operational environment. Example enterprise IPv4 addresses also require checking against existing 10.10.x.x monitoring targets.

## Building A device management worksheet

| Device     | Image                   | Management IPv4       | SSH tested? | Log received? |
|------------|-------------------------|-----------------------|-------------|---------------|
| HQ-R1      | Cisco IOL L3            | TBD / verified unused | No          | No            |
| HQ-SW1     | Cisco IOL L2            | TBD / verified unused | No          | No            |
| HQ-SW2     | Cisco IOL L2            | TBD / verified unused | No          | No            |
| Linux host | Monitoring + automation | Find actual VMnet8 IP | N/A         | Collector     |

## Do not advance to Building B until all six are true

- [ ] Address plan approved for IPv4 and IPv6 without overlaps

- [ ] Building A VLAN and gateway tests pass

- [ ] Cisco hostnames, management addressing and SSH manually bootstrapped

- [ ] Linux host Python/Netmiko backup and one low-risk automation change verified

- [ ] A new uniquely identifiable Cisco syslog event found in Alloy -> Loki -> Grafana

- [ ] EVE topology, tests and sanitized configs committed to GitHub

## Repeatable Git workflow

> cd ~/Desktop/enterprise-network-engineering-lab/India  
> git status  
> \# Work only in the relevant phases/\<lab>/ directory; review secrets before staging.  
> git add Networking/enterprise-network-engineering-lab/phases/\<phase>/\<lab>/  
> git --no-pager diff --cached  
> git commit -m "lab: verify \<topic> in cumulative enterprise network"  
> git push origin main

Your observability live deployment stays at /opt/monitoring. The Git repository stores its configuration copy under Networking/observability/stack. Do not restart the Docker project or overwrite running deployment files merely to begin a new lab.
