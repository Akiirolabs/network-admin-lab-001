# Step-by-step implementation
**Operator: Brian Bovell · Status: instructions, not completed work**

## 1. Prepare the simulation
1. Open Cisco Packet Tracer and record its version under Help → About.
2. Create a blank topology. Add and rename the nine devices listed in the design inventory.
3. Cable every link exactly as shown in the port map. Wait for links/STP to settle; an initial amber switch port is not necessarily a fault.
4. Save as `LAB-001-01-cabled.pkt` locally. Take an actual topology screenshot.
5. On each router/switch CLI, answer `no` to the initial configuration dialog if offered, press Enter, and enter `enable`. These reference files assume clean devices, not previously configured equipment.

## 2. Configure switching
1. Paste [SW1.cfg](../configs/SW1.cfg) into SW1’s CLI, then [SW2.cfg](../configs/SW2.cfg) into SW2’s CLI. Paste in sections and inspect for rejected commands.
2. In privileged EXEC, run `show vlan brief`, `show interfaces trunk`, and `show spanning-tree vlan 99` on each switch.
3. Expect VLANs 10, 20, 30, 99, and 999; native VLAN 999 on both ends of every trunk; allowed VLANs 10,20,30,99,999.
4. VLAN 99 SVI reachability depends on an active forwarding port/trunk carrying VLAN 99. It may not be up before EDGE1 and trunk links are active.

## 3. Configure routing, DHCP, policy, and NAT
1. Paste [EDGE1.cfg](../configs/EDGE1.cfg) on EDGE1, checking each section for errors.
2. Paste [ISP1.cfg](../configs/ISP1.cfg) on ISP1.
3. Run `show ip interface brief` on both routers. Used physical links should be up/up. EDGE1’s routed subinterfaces 10,20,30,99 should have the planned addresses. Subinterface 999 intentionally has no IP.
4. On EDGE1 run `show ip route`, `show access-lists`, and `show ip nat statistics`. Expect connected lab routes and a default route via 198.51.100.1.
5. Do not add a private-network return route on ISP1: replies return to EDGE1’s translated WAN address. NAT translations will appear only after traffic is generated.

## 4. Configure endpoints and services
On each static endpoint, open Desktop → IP Configuration → Static and enter:

| Host | IP | Mask | Gateway | DNS |
|---|---|---|---|---|
| APP1 | 10.20.30.10 | 255.255.255.0 | 10.20.30.1 | 10.20.30.10 |
| ADMIN1 | 10.20.99.10 | 255.255.255.0 | 10.20.99.1 | 10.20.30.10 |
| PUBLIC1 | 203.0.113.10 | 255.255.255.0 | 203.0.113.1 | 203.0.113.10 |

1. On APP1, open Services → DNS → On. Add A records `intranet.lab.test` → `10.20.30.10` and `portal.lab.test` → `203.0.113.10`.
2. On APP1, open Services → HTTP → On. Edit `index.html` to include `LAB-001 INTERNAL APPLICATION — Brian Bovell` and save. HTTP is a reachability probe, not a production application-security example.
3. On PUBLIC1, enable DNS and add `portal.lab.test` → `203.0.113.10`. Enable HTTP and edit its index page to display `LAB-001 SIMULATED PUBLIC PORTAL — Brian Bovell`.
4. On both servers, leave the DHCP service Off; EDGE1 provides client DHCP.
5. On STAFF1 and GUEST1, open Desktop → IP Configuration → DHCP. Confirm staff receives 10.20.10.100–199 with DNS 10.20.30.10; guest receives 10.20.20.100–199 with DNS 203.0.113.10. The exact lease address depends on allocation history; do not assume both clients receive .100.
6. If needed, use Desktop → Command Prompt `ipconfig /release`, then `ipconfig /renew`, or toggle Static → DHCP. Run `ipconfig /all` and record the actual address, mask, gateway, and DNS.

## 5. Establish and preserve a baseline
1. Execute every test in [verification](03-verification.md). First prove destinations work from ADMIN1; then run deny tests.
2. Capture actual outputs/screenshots to `evidence/`. Use IDs from the results register.
3. On each router/switch run `copy running-config startup-config` and accept the default destination filename.
4. Save `LAB-001-02-baseline.pkt`. Keep this file unchanged; save a separate incident working copy.
5. Export actual running configurations using `show running-config`; save separately from the supplied reference configurations. Record any differences and compatibility adjustments.

## 6. Execute incidents and hand over
Follow the incident guide one fault at a time. Capture the fault and correction, rerun the entire baseline, save a recovered `.pkt`, and complete the report. If a command is unsupported, preserve the error, identify the simulator/device version, document the replacement, and retest; do not mark the unexecuted command as verified.

## Administration scope
Use device consoles in this lab. Remote management, AAA, SSH keys, password standards, logging infrastructure, and production hardening are outside this baseline. Unused access ports are shut down and host-facing ports use PortFast/BPDU Guard. These measures do not make the overall design production-ready.
