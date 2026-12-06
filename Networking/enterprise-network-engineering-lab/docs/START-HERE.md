# Exact getting-started checklist

## 0 — Prepare local Git and GitHub
1. Install Git and Python 3.10+ on your automation PC. Configure `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"` with YOUR actual details.
2. Extract this repository, open a terminal in its root, and run `git init -b main`, `git add .`, `git commit -m "chore: scaffold enterprise lab"`.
3. Create a NEW empty public or private repository at github.com named `enterprise-network-engineering-lab` (do not auto-create a README/LICENSE).
4. Set `git remote add origin https://github.com/YOUR-USERNAME/enterprise-network-engineering-lab.git` and `git push -u origin main`. Authenticate with your approved method (Git Credential Manager, SSH, or PAT); do not paste a token into the remote URL or commit it.
5. After EVERY verified milestone: `git add . && git commit -m "lab: <description>" && git push`.

## 1 — Build only the starting topology
- Nodes: HQ-R1 (IOL L3), HQ-SW1 (IOL L2), HQ-SW2 (IOL L2), PC-IT (VPCS), PC-HR (VPCS), PC-FIN (VPCS). Add an automation Linux host on VLAN 99 after the management VLAN works.
- Links (example interface names; verify your image): HQ-R1 Ethernet0/0 <-> HQ-SW1 Ethernet0/0; HQ-SW1 Ethernet0/1 <-> HQ-SW2 Ethernet0/0; HQ-SW1 Ethernet0/2 <-> PC-IT; HQ-SW2 Ethernet0/1 <-> PC-HR; HQ-SW2 Ethernet0/2 <-> PC-FIN; HQ-SW1 Ethernet0/3 <-> automation Linux host (later).
- In EVE-NG: Create lab `enterprise-master`, add nodes, add those links, boot nodes, open console, record interface names in `docs/device-inventory.md`. SAVE topology / export `.unl` when ready; keep virtual OS images out of GitHub.
- **Do not introduce FortiGate yet.** Add it after the campus network works, or in an isolated FortiGate pod.

## 2 — Execute exact labs in order
- [Lab 61](../phases/01-network-foundations/01-ios-navigation-lab-61/README.md) — CLI, interface discovery and configuration persistence.
- [Lab 62](../phases/01-network-foundations/02-initial-configuration-lab-62/README.md) — SSH, local account and console hardening. Console first; SSH tested only after management subnet exists.
- [Lab 64](../phases/01-network-foundations/03-ipv4-subnetting-lab-64/README.md) — IP allocation and ping targets.
- [Lab 1](../phases/01-network-foundations/04-vlans-trunking-lab-01/README.md) — VLANs and trunks; routing intentionally absent.
- [Lab 2](../phases/01-network-foundations/05-inter-vlan-routing-lab-02/README.md) — subinterfaces, gateway testing and SSH verification.

## 3 — Validate and publish
- Capture `show version`, `show ip interface brief`, `show vlan brief`, `show interfaces trunk`, `show ip route`, ping tests and SSH evidence at the relevant milestone.
- Sanitise config dumps before committing: remove secrets and private addressing if this becomes a real production network. All sample addresses here are lab-only.
- Export and commit `.unl` and **sanitised** text configuration snapshots for each working milestone. Never put proprietary Cisco/FortiOS images in Git.
- Create milestone tags: `git tag phase-01-complete && git push origin phase-01-complete` only after all Phase 1 tests pass.

## 4 — Automation learning ladder
0. Linux/Python venv, Git workflow and SSH connectivity.
1. YAML inventory (devices, roles and expected addresses), Jinja2 rendered templates saved to files.
2. Netmiko SHOW-only device discovery/backup; config deployments only after manual approval and backup.
3. Pytest and parsing/validation; Ansible inventory and playbooks.
4. FortiGate REST API after learning API authentication, permissions and token storage.
5. NETCONF/RESTCONF/YANG **on an appropriate IOS XE virtual router or sandbox**, if your particular IOL image has no server support. Do not confuse generic SSH with NETCONF.
6. Telemetry and gNMI on compatible images; Terraform providers and NSO as optional specialist pods.

See `automation/README.md` for runnable starting examples.
