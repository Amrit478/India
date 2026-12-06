# Lab 1 — VLANs & 802.1Q Trunking

**Topology:** R1 E0/0 — SW1 E0/0; SW1 E0/1 — SW2 E0/0; IT on SW1 E0/2; HR and FIN on SW2 E0/1,E0/2. VLAN 99 management Linux host is on SW1 E0/3 when available. Adjust interfaces to your image.

On BOTH switches:
```cisco
conf t
vlan 10
 name IT
vlan 20
 name HR
vlan 30
 name FINANCE
vlan 40
 name SERVERS
vlan 99
 name MGMT
end
```
On SW1:
```cisco
conf t
interface Ethernet0/0
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
 no shutdown
interface Ethernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
 no shutdown
interface Ethernet0/2
 switchport mode access
 switchport access vlan 10
 spanning-tree portfast
 no shutdown
interface Ethernet0/3
 switchport mode access
 switchport access vlan 99
 spanning-tree portfast
 no shutdown
end
copy run start
```
On SW2:
```cisco
conf t
interface Ethernet0/0
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,99
 no shutdown
interface Ethernet0/1
 switchport mode access
 switchport access vlan 20
 spanning-tree portfast
 no shutdown
interface Ethernet0/2
 switchport mode access
 switchport access vlan 30
 spanning-tree portfast
 no shutdown
end
copy run start
```

Set PCs in VPCS consoles:
```text
PC-IT> ip 10.10.10.11/24 10.10.10.1
PC-HR> ip 10.10.20.11/24 10.10.20.1
PC-FIN> ip 10.10.30.11/24 10.10.30.1
```
These are three **different VPCS consoles**; the `PC-IT>` labels are illustrative prompts, not pasteable text. Run `save` per VPCS.

1. Check `show vlan brief`, `show interfaces trunk`, `show mac address-table dynamic` on each switch.
2. Before Lab 2, inter-VLAN ping (IT -> HR) should **fail** by design because router subinterfaces do not yet exist.
3. If `switchport trunk encapsulation dot1q` is needed on your IOL image, set it before `switchport mode trunk`; many images do not expose that command.
4. Commit outputs and sanitized configs after verification.

**Pass:** VLANs and trunks correct; inter-VLAN ping not yet possible.
