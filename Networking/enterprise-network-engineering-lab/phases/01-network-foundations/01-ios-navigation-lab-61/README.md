# Lab 61 — IOS Navigation & Basic Commands

**Goal:** Know IOS modes and discover correct IOL interface names before any production-like changes.

1. Open console to HQ-R1 and HQ-SW1 in EVE-NG; wait for prompt. Do not assume interfaces are `GigabitEthernet`—IOL commonly uses `Ethernet` names.
2. At `Router>` / `Switch>`: `?`, `show ?`, `enable`.
3. In privileged mode: `show version`, `show running-config`, `show startup-config`, `show ip interface brief`, `show interfaces`, `show clock`, `show protocols`.
4. Enter `configure terminal`, observe `(config)#`; use `interface ?` and `do show ip interface brief`; exit with `end`.
5. Set only hostnames: on router `hostname HQ-R1`; on first switch `hostname HQ-SW1`; on second switch `hostname HQ-SW2`.
6. Run `copy running-config startup-config`; verify `show startup-config | include hostname`.
7. Evidence: save console transcripts / actual screenshots, image versions, and a table of discovered interfaces.
8. Git: commit `lab: complete IOS navigation and inventory`.

**Pass:** Can explain modes, show correct interfaces and prove hostnames persist.
