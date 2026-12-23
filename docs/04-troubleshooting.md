# Controlled incident exercises
**Fictional incident descriptions; no incidents have been executed.** Use only the isolated simulation. Start each incident from a copy of the known-good baseline, introduce one fault, collect evidence, correct it, and rerun T01–T15. Do not save the faulty running configuration over the known-good baseline.

## INC-001 · Missing guest VLAN on the inter-switch trunk
**Scenario symptom:** guest lease renewal fails or guest traffic stops; staff remains operational.

Inject on SW1:
```text
configure terminal
interface GigabitEthernet0/2
 switchport trunk allowed vlan 10,30,99,999
end
```
On GUEST1 release/renew DHCP (or toggle Static → DHCP); an existing lease may remain until renewal, so record the address state. On both switches collect `show interfaces trunk`, `show vlan brief`, and `show interfaces GigabitEthernet0/1 switchport`; also inspect SW1 G0/2 with `show interfaces GigabitEthernet0/2 switchport`.

**Diagnostic reasoning:** VLAN 20 still exists and its access port remains assigned, but one trunk excludes it. Compare both ends; do not assume VLAN creation equals forwarding eligibility.

Restore on SW1:
```text
configure terminal
interface GigabitEthernet0/2
 switchport trunk allowed vlan 10,20,30,99,999
end
```
Renew the guest lease; verify T04/T09/T10/T12, then the complete baseline. Preserve before/after trunk output and client evidence.

## INC-002 · Wrong DNS supplied to staff
**Scenario symptom:** new staff DNS lookups fail while the public server remains reachable by IP.

Inject on EDGE1:
```text
configure terminal
ip dhcp pool STAFF
 no dns-server
 dns-server 10.20.30.99
end
```
Renew STAFF1’s lease and confirm its actual DNS field changed to 10.20.30.99. Browse `http://203.0.113.10` as an IP baseline. Use a previously unqueried hostname, `newcheck.lab.test`, to avoid cached answers. First create that A record on APP1 pointing to 10.20.30.10. Compare a DNS query from STAFF1 with one from ADMIN1 (whose DNS configuration was not changed), using Simulation mode. The unassigned DNS address should not reply.

Restore on EDGE1:
```text
configure terminal
ip dhcp pool STAFF
 no dns-server
 dns-server 10.20.30.10
end
```
Renew and verify the corrected client DNS field. Query `newcheck.lab.test` again, then repeat the full baseline. Capture the incorrect lease option, failed lookup, correction, and successful DNS exchange. A successful IP request with a failed name request narrows the problem but is not sufficient alone to prove the root cause.

## INC-003 · Missing default route
**Scenario symptom:** internal staff HTTP works while simulated public services fail.

Inject on EDGE1:
```text
configure terminal
no ip route 0.0.0.0 0.0.0.0 198.51.100.1
end
```
The default route is now absent. Use `show running-config`, `show ip route`, and `show ip interface brief`; confirm STAFF1 can still open the internal application. Compare local versus remote reachability before making a routing diagnosis. Capture the absent default route and the failed public request.
Restore on EDGE1:
```text
configure terminal
ip route 0.0.0.0 0.0.0.0 198.51.100.1
end
```
Confirm the default route via .1 and restore T08/T09/T13, then all tests. Capture route evidence and service behavior before/after. Run `copy running-config startup-config` on changed devices only after the corrected configuration passes verification; save a separate recovered `.pkt`.

## Required incident record
Use [the template](../evidence/incident-template.md). Distinguish the deliberately injected root cause from diagnostic observations. Record actual investigation time only if measured. Include a prevention action such as trunk-list review, DHCP option validation, or pre/post-change route checks.
