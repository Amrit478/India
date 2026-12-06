# Lab 64 — IPv4 Subnetting

1. Open `docs/ip-addressing.md`; start with the HQ allocation 10.10.0.0/16.
2. Calculate subnet network, first/last usable, broadcast and mask for VLANs 10, 20, 30, 40 and 99.
3. Record reason for using simple /24 subnet allocations in initial campus lab; separately solve a VLSM exercise: 100 clients -> /25, 50 -> /26, 20 -> /27, 10 -> /28 (non-overlapping, beginning 10.20.0.0/24).
4. Use `ipcalc` or Python `ipaddress` to verify and record results.
5. Allocate: IT .11/24 GW .1; HR .11/24 GW .1; FIN .11/24 GW .1; management SW1 .11, SW2 .12, automation Linux .50, R1 .1.
6. Update `docs/ip-addressing.md` and commit `lab: document VLSM and HQ addressing`.

**Pass:** No overlap, correct masks/broadcasts, and each host has documented gateway.
