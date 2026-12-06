# Phase 1 verification matrix

| Test | Command | Expected |
|---|---|---|
| Device identity | `show version`, `show running-config | include hostname` | Correct image and hostname |
| Interface discovery | `show ip interface brief` | Expected links and SVIs |
| VLAN membership | `show vlan brief` (switch) | IT 10 / HR 20 / FIN 30 / MGMT 99 |
| Trunks | `show interfaces trunk` | VLANs 10,20,30,99 allowed |
| No inter-VLAN routing (Lab 1) | `ping 10.10.20.11` from IT | Expected failure prior to Lab 2 |
| Inter-VLAN routing (Lab 2) | `ping 10.10.20.11` from IT | Success (unless ACL added) |
| Gateway | `ping 10.10.10.1` from IT | Success |
| Management | SSH from Linux to SW1/SW2/R1 | Successful login |
| Persistence | `copy running-config startup-config` and reboot | Config persists |

Record actual results and screenshots in each lab's `verification.md`.
