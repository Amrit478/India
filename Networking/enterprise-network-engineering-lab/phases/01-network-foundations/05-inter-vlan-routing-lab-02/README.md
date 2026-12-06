# Lab 2 — Inter-VLAN Routing (router-on-a-stick)

On HQ-R1, use the actual Ethernet interface connected to SW1:
```cisco
conf t
interface Ethernet0/0
 no ip address
 no shutdown
interface Ethernet0/0.10
 encapsulation dot1Q 10
 ip address 10.10.10.1 255.255.255.0
interface Ethernet0/0.20
 encapsulation dot1Q 20
 ip address 10.10.20.1 255.255.255.0
interface Ethernet0/0.30
 encapsulation dot1Q 30
 ip address 10.10.30.1 255.255.255.0
interface Ethernet0/0.99
 encapsulation dot1Q 99
 ip address 10.10.99.1 255.255.255.0
end
copy running-config startup-config
```
On HQ-SW1:
```cisco
conf t
interface Vlan99
 ip address 10.10.99.11 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy run start
```
On HQ-SW2:
```cisco
conf t
interface Vlan99
 ip address 10.10.99.12 255.255.255.0
 no shutdown
ip default-gateway 10.10.99.1
end
copy run start
```
1. Check `show ip interface brief` and `show ip route` on R1; VLAN 10/20/30/99 must appear connected.
2. Check `show interfaces trunk` on both switches and `show ip interface brief` for Vlan99.
3. From IT VPCS: `ping 10.10.10.1`, `ping 10.10.20.11`, `ping 10.10.30.11`.
4. Configure your Linux automation host NIC (attached to SW1 VLAN 99) with 10.10.99.50/24 and GW 10.10.99.1; the exact Linux command depends on your OS/network manager. Confirm `ping 10.10.99.11`, `.12` and `.1`.
5. From Linux: `ssh netadmin@10.10.99.11`, `.12`, `.1` and validate enabled SSH in Lab 62.
6. Run `python automation/python/validate_plan.py`; with virtualenv and credentials configured, run `python automation/python/backup_configs.py`.
7. Capture screenshot and sanitized startup-config snapshots, export the EVE-NG `.unl`, and commit `lab: complete HQ inter-VLAN routing`.
8. Only AFTER all tests pass, tag: `git tag phase-01-complete && git push origin phase-01-complete`.

**Pass:** VLAN hosts route through R1, management IPs reachable via VLAN 99, SSH tests pass, backups complete, Git history contains evidence.
