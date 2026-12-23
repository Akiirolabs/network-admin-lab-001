# Network Implementation and Service Recovery Report
**LAB-001 · Revision 1.0 · Brian Bovell**

| Control | Value |
|---|---|
| Portfolio author / named report owner | Brian Bovell |
| Scenario organization | Cedar Grove Design — fictional |
| Scenario dates | March 2–6, 2026 — fictional planning calendar |
| Actual execution dates | Pending |
| Platform/version | Cisco Packet Tracer — actual version pending |
| Classification | Public portfolio; simulated environment |
| Release status | Design issued; operational acceptance pending |

## Executive statement
This package specifies a small-office network with four VLANs, centralized router DHCP, internal/external simulated DNS services, client access restrictions, and NAT/PAT. It includes a reproducible implementation procedure, fifteen acceptance tests, three fault-recovery exercises, and handover controls. The design builds on Brian Bovell’s existing lab networking and professional troubleshooting background.

**No simulator execution or measured network results are asserted in this revision.** Supplied configurations are reference inputs, not exports from running devices. Fictional scenario dates do not represent completed work or employment. The project is intended to produce verifiable portfolio evidence when executed.

## Business requirements and implementation
| Requirement | Design response | Acceptance evidence |
|---|---|---|
| Separate user roles | VLANs 10,20,30,99; explicit trunks | T01–T02 |
| Consistent client addressing | Separate DHCP pools with infrastructure exclusions | T03–T04 |
| Staff access to internal application | DNS/HTTP exceptions before private-address denies | T06–T08/T14 |
| Guest restrictions | Guest inbound ACL blocks RFC1918 destinations | T09–T10/T12 |
| Controlled management access | Dedicated management VLAN; client private-address denies | T05/T11–T12 |
| Simulated public connectivity | Default route and NAT overload at EDGE1 | T08–T09/T13 |
| Recoverable configuration | Baseline files, startup saves, and reopen/regression checks | T15 and incident records |

The management network is permitted as a trusted source, but this exercise does not implement remote login, full bidirectional isolation, or production hardening.

## Method
Build clean devices using the port/address plan and reference configurations. Establish working destinations before testing denies. Capture DNS transactions, DHCP bindings, routing output, ACL match evidence, and NAT translations. Inject one fault per incident and compare pre-fault, failed, and recovered states. Preserve real timestamps and evidence paths.

## Results register
| Area | Expected outcome | Actual status |
|---|---|---|
| Switching and routing | VLAN/trunk consistency; correct active interfaces and routes | NOT RUN |
| DHCP | Correct staff/guest subnet, gateway, and DNS options | NOT RUN |
| Applications/DNS | Staff internal/public; guest public | NOT RUN |
| Access restrictions | Guest internal/management blocked; staff management and server ICMP blocked | NOT RUN |
| Translation | Staff/guest inside-local mapped to EDGE1 198.51.100.2 | NOT RUN |
| Recovery and persistence | All faults corrected; full baseline passes after reopening | NOT RUN |

Authoritative per-test actual results: [results.csv](../evidence/results.csv). Current completed tests: **0/15**. No uptime, latency, loss rate, time savings, recovery duration, or successful deployment metrics are claimed.

## Incident summary — planned exercises
| Incident | Injected condition | Expected corrective action | Actual finding/result |
|---|---|---|---|
| INC-001 | VLAN 20 omitted from SW1 inter-switch trunk | Restore allowed VLAN list; renew guest lease | Pending |
| INC-002 | Staff DHCP advertises unassigned DNS address | Correct DHCP DNS option; renew client; verify DNS exchange | Pending |
| INC-003 | Missing default route | Restore valid next hop 198.51.100.1 | Pending |

## Limitations and residual risks
Single router and single trunk paths provide no high availability. Router-on-a-stick concentrates bandwidth and failure impact. ACLs are stateless, trusted server/admin sources remain broadly permitted, and same-VLAN traffic bypasses router ACLs. The public network is simulated. Packet Tracer models only part of real device behavior. Production adoption would require capacity, resiliency, AAA, secure management, logging, monitoring, IPv6, and change-control review.

## Handover and recommendation
Do not approve operational completion until every test has evidence, all failures have dispositions, three incident records are complete, and a saved baseline passes reopening and regression. Subsequent portfolio work can extend this environment with monitoring, automated configuration backup, and redundant routing.

## Named authorship signature
**/s/ Brian Bovell**  
Typed attribution applied at Brian Bovell’s request for this portfolio lab design and report package. This is a typed name, not a handwritten or cryptographic signature. Documentation/configuration drafts were prepared with AI assistance. This attribution does not attest that Brian has executed the lab or approved measured results.

## Execution acceptance signature — pending
I confirm that I personally performed or reviewed the recorded lab execution, that attached actual results accurately reflect observations, and that fictional scenario details remain identified.

**Operator:** Brian Bovell  
**Completion signature:** ____________________  
**Actual date/time/timezone:** ____________________  
**Evidence revision / commit:** ____________________  
**Decision:** Pending execution and evidence review
