# Verification and results
**Current status: all operational tests NOT RUN.** Expected behavior is a test oracle, not measured evidence.

Use [results.csv](../evidence/results.csv) as the authoritative test register. Record actual timestamps with timezone; leave fictional dates out of execution records. Status values: NOT RUN, PASS, FAIL, BLOCKED. Record actual behavior even when it disagrees with this design.

## Execution sequence
1. T01–T02: capture `show vlan brief`, `show interfaces trunk`, `show ip interface brief`, and EDGE1 `show ip route`.
2. T03–T04: renew leases and capture client `ipconfig /all` plus EDGE1 `show ip dhcp binding` and `show ip dhcp pool`.
3. T05–T06: prove management reachability and both application services from ADMIN1. This must pass before negative tests are meaningful.
4. T07–T09: use Desktop → Web Browser, type the full HTTP URL, and click Go. Capture the URL and distinct response page. In Simulation mode, filter DNS and HTTP and capture the DNS request/reply if the PC lacks a supported `nslookup` command. A browser page alone can be cached; confirm a DNS exchange when claiming DNS verification.
5. T10–T12 and T14: capture EDGE1 `show access-lists` immediately before and after each attempt. Expect the relevant `deny ip any 10.0.0.0 0.255.255.255` match count to increase. Background traffic can also affect counters; isolate the attempt or inspect the exact dropped PDU in Simulation mode. If the simulator does not expose usable counters, use a dropped PDU with matching source/destination and ACL context as evidence. If neither can be captured, mark the enforcement evidence BLOCKED.
6. T13: run repeated `ping 203.0.113.10` from staff and guest; immediately run `show ip nat translations` and `show ip nat statistics` on EDGE1. Capture inside-local addresses and inside-global 198.51.100.2. ICMP entries can expire quickly; active HTTP traffic is an additional way to create a translation. ISP1 has no route to private networks, so successful translated traffic plus the NAT table provides stronger evidence than ping alone.
7. T15: save startup configs and the `.pkt`; reopen a copy and repeat T01–T14. Record regression evidence separately.

## Interpretation notes
- First pings may lose a packet while ARP resolves. Retry after convergence and record both attempts rather than hiding the initial result.
- A staff/guest ping to its own router gateway is intentionally denied by the private-address ACL. It is not the connectivity acceptance test.
- Guest requests to the internal DNS name may fail at name resolution because PUBLIC1 does not serve that name. Use the internal server IP for the guest isolation test.
- ACLs do not filter same-VLAN traffic. They also do not establish stateful sessions or protect every router control-plane service.
- From ADMIN1, ping the relevant server before diagnosing a guest/staff timeout as a policy success.

## Per-test evidence entry
Record: test ID, actual device/source IP, command or URL, expected result, actual result, timestamp/timezone, screenshot/transcript path, and disposition. A PASS requires matching observable behavior and evidence. No invented packet counts, screenshots, durations, or successful outputs.
