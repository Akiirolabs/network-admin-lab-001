# Design specification · LAB-001
**Portfolio author: Brian Bovell**

## Fictional engagement
Cedar Grove Design, a fictional small business, requires separate staff, guest, server, and management networks. Build the design in a standalone Packet Tracer file. Estimated effort: 6–10 hands-on hours; the fictional schedule distributes tasks over five days.

## Inventory
- 2 × Cisco 2911 routers: EDGE1 and ISP1.
- 2 × Cisco 2960-24TT switches: SW1 and SW2.
- 3 × PC-PT hosts: STAFF1, GUEST1, ADMIN1.
- 2 × Server-PT hosts: APP1 and PUBLIC1.
- Copper straight-through for host/switch and router/switch links; crossover for switch/switch and router/router links, or Packet Tracer’s automatic cable selector.

Record the actual Packet Tracer version in the report. Device models matter: the configurations use 2911 `GigabitEthernet0/0` and 2960 `FastEthernet0/1` naming. Different models require explicit interface mapping before pasting.

## Address plan
| Segment | VLAN | Subnet | Gateway | Assignment |
|---|---:|---|---|---|
| Staff | 10 | 10.20.10.0/24 | 10.20.10.1 | DHCP .100–.199; DNS 10.20.30.10 |
| Guest | 20 | 10.20.20.0/24 | 10.20.20.1 | DHCP .100–.199; DNS 203.0.113.10 |
| Servers | 30 | 10.20.30.0/24 | 10.20.30.1 | APP1 .10 static |
| Management | 99 | 10.20.99.0/24 | 10.20.99.1 | SW1 .2; SW2 .3; ADMIN1 .10 static |
| Unused native | 999 | No Layer 3 subnet | None | Untagged/native parking VLAN; no clients |
| Simulated WAN | — | 198.51.100.0/30 | EDGE1 next hop .1 | ISP1 .1; EDGE1 .2 |
| Simulated public services | — | 203.0.113.0/24 | 203.0.113.1 | PUBLIC1 .10 static |

WAN and public service addresses are documentation ranges used solely in the simulation. No address here represents a real organization’s infrastructure.

## Port map
| Device | Port | Peer | Role |
|---|---|---|---|
| EDGE1 | G0/0 | SW1 G0/1 | 802.1Q trunk |
| EDGE1 | G0/1 | ISP1 G0/0 | WAN |
| SW1 | G0/2 | SW2 G0/1 | 802.1Q trunk |
| SW1 | Fa0/1 | STAFF1 Fa0 | Access VLAN 10 |
| SW1 | Fa0/2 | APP1 Fa0 | Access VLAN 30 |
| SW1 | Fa0/3 | ADMIN1 Fa0 | Access VLAN 99 |
| SW2 | Fa0/1 | GUEST1 Fa0 | Access VLAN 20 |
| ISP1 | G0/1 | PUBLIC1 Fa0 | Public service segment |

## Access policy
| Source | Destination/service | Expected policy |
|---|---|---|
| Staff | APP1 DNS UDP/TCP 53 and HTTP TCP 80 | Allow |
| Staff | Other RFC1918 destinations, including management | Deny |
| Staff | Simulated public network | Allow; translate at EDGE1 |
| Guest | APP1 or other RFC1918 destinations | Deny |
| Guest | PUBLIC1 DNS/HTTP | Allow; translate at EDGE1 |
| Admin | All lab segments | Allow for administration and baseline checks |

DHCP client UDP 68→67 must be permitted before private-address denies. The staff DNS/HTTP exceptions must precede the private-network denies. ACLs apply inbound on EDGE1’s staff and guest subinterfaces; reply packets from servers arrive on a different subinterface. Source subnet checks in final permits limit accidental cross-subnet access but do not provide complete anti-spoofing.

Traffic within a VLAN never traverses these router ACLs. Other RFC1918 traffic from staff/guest is deliberately blocked, including pings to their gateway; use a remote allowed target when testing routed connectivity. Switch SVIs do not enable inter-VLAN routing on a 2960.

## Acceptance
All 15 tests in the results register must have actual results and evidence before completion approval. Negative tests require a working destination baseline and an ACL deny-counter increase or captured dropped PDU. A timeout by itself does not prove policy enforcement. Each incident must include reproduction, diagnostic evidence, correction, and full regression testing.
