# Segmented Small-Office Network Lab
**Brian Bovell · Network Administration Portfolio · LAB-001 · Revision 1.0**

> Status: authored lab design and execution guide. Packet Tracer execution has not been performed or verified. All outcomes are expected results until supported by captured evidence. The five-day customer engagement and its dates are fictional scenario material, not employment history or backdated work.

Design, configure, troubleshoot, and document a small-office network with four VLANs, DHCP, DNS, router-on-a-stick, NAT/PAT, and explicit access controls. This project builds on Brian Bovell’s Cisco switching practice, gateway/host configuration, troubleshooting, and log-analysis background.

## Start here
1. Read the [design and acceptance criteria](docs/01-design.md).
2. Follow the [complete build guide](docs/02-build-guide.md) in Cisco Packet Tracer.
3. Execute the [verification plan](docs/03-verification.md) and save actual evidence.
4. Work through [three controlled incidents](docs/04-troubleshooting.md).
5. Follow the [fictional five-day schedule](docs/05-scenario-journal.md).
6. Complete the [professional report](docs/06-report.md), then the [handover checklist](docs/07-handover.md).

## Deliverables
- Device configurations: [EDGE1](configs/EDGE1.cfg), [SW1](configs/SW1.cfg), [SW2](configs/SW2.cfg), [ISP1](configs/ISP1.cfg).
- [Results register](evidence/results.csv), [evidence instructions](evidence/README.md), [incident template](evidence/incident-template.md).
- [Source references](docs/08-references.md) and [static consistency checker](scripts/check_lab.py).

## Topology
```mermaid
flowchart LR
  PUB["PUBLIC1 · DNS/HTTP
203.0.113.10/24"] ---|"Fa0 ↔ G0/1"| ISP["ISP1
G0/1: 203.0.113.1
G0/0: 198.51.100.1"]
  ISP ---|"G0/0 ↔ G0/1 · /30"| EDGE["EDGE1
G0/1: 198.51.100.2
G0/0: 802.1Q trunk"]
  EDGE ---|"G0/0 ↔ G0/1"| SW1[SW1]
  SW1 ---|"G0/2 ↔ G0/1 · trunk"| SW2[SW2]
  SW1 ---|"Fa0/1 · VLAN 10"| STAFF[STAFF1]
  SW1 ---|"Fa0/2 · VLAN 30"| APP["APP1 · DNS/HTTP
10.20.30.10"]
  SW1 ---|"Fa0/3 · VLAN 99"| ADMIN["ADMIN1
10.20.99.10"]
  SW2 ---|"Fa0/1 · VLAN 20"| GUEST[GUEST1]
```

## Scope and limits
This is an IPv4 educational simulation. The ISP and public services are simulated; there is no real Internet connection. HTTP is a simple application-reachability probe. ACLs are stateless and enforce specific client-origin access restrictions; this is not a production zero-trust design or complete bidirectional isolation. Server and management VLANs are trusted in this exercise. No wireless, HA, OSPF, IPv6, production deployment, or completed certification is claimed.

No `.pkt` file or simulator screenshots are supplied because the simulation has not been executed. Save your own completed files using the guide. Commit dates must reflect actual publication dates; scenario dates remain inside the documentation.

## Local document check
```sh
python3 scripts/check_lab.py
```
This checks document/configuration consistency only. It cannot validate IOS syntax, simulator compatibility, forwarding, or operational results.

**Prepared for and credited to:** Brian Bovell. Documentation and configuration drafts prepared with AI assistance; Brian’s execution and completion approval remain pending.
