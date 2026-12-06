# Device inventory

| Hostname | Image | Role | Interface notes | Management IP |
|---|---|---|---|---|
| HQ-R1 | IOL L3 | Router-on-a-stick | E0/0 to SW1 E0/0 | 10.10.99.1 (subif) |
| HQ-SW1 | IOL L2 | Access | E0/0 to R1; E0/1 to SW2 | 10.10.99.11 |
| HQ-SW2 | IOL L2 | Access | E0/0 to SW1 | 10.10.99.12 |
| PC-IT | VPCS | IT | to SW1 E0/2 | 10.10.10.11 |
| PC-HR | VPCS | HR | to SW2 E0/1 | 10.10.20.11 |
| PC-FIN | VPCS | Finance | to SW2 E0/2 | 10.10.30.11 |
| AUTO-LNX | Linux | automation | to SW1 E0/3 (later) | 10.10.99.50 |

**Important:** IOL interface numbering varies. Record the real interfaces from `show ip interface brief` / `show interfaces status`; adapt examples before pasting.
