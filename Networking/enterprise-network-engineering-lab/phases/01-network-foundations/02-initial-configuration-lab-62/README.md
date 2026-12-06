# Lab 62 — Initial Configuration / SSH

**Goal:** Harden the three devices locally first. Network SSH connectivity is tested after Lab 2 provides VLAN 99 gateways.

On each device, customize these console-entered commands (do not commit real secrets):

```cisco
configure terminal
hostname HQ-R1
no ip domain-lookup
ip domain-name lab.example
username netadmin privilege 15 secret <TYPE-A-UNIQUE-PASSWORD-AT-CONSOLE>
enable secret <TYPE-A-DIFFERENT-PASSWORD-AT-CONSOLE>
service password-encryption
crypto key generate rsa modulus 2048
ip ssh version 2
line console 0
 logging synchronous
 login local
 exec-timeout 10 0
line vty 0 4
 login local
 transport input ssh
 exec-timeout 10 0
banner motd ^CAuthorized lab use only.^C
end
copy running-config startup-config
```

Repeat with `hostname HQ-SW1` / `HQ-SW2`. On some images `crypto key generate rsa` prompts for modulus interactively; run `crypto key generate rsa` and enter `2048` if the one-line form fails. Avoid `service password-encryption` as your only secret protection: it is not strong encryption.

1. Check `show ip ssh`, `show running-config | section line vty`, `show running-config | include hostname`.
2. If SSH/keygen unsupported, record exact error and image version; **do not claim pass**.
3. Do not turn on Telnet as a fallback. Console access still works.
4. After Labs 1/2, assign management IPs per lab files and connect automation Linux host to VLAN 99.
5. Test `ssh netadmin@10.10.99.11`, then `.12` and `.1` from Linux; record outcomes.
6. Commit only a **redacted** configuration / sample template, never hashes or secrets unnecessarily.

**Pass:** Console is secured; keys and SSH enabled; SSH reachability passes once VLAN 99 is online.
