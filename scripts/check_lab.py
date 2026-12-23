"""Static consistency checks only; not an IOS/simulator execution test."""
from pathlib import Path
import csv
import ipaddress
import re

root = Path(__file__).resolve().parents[1]
checks = 0

def check(condition, message):
    global checks
    if not condition:
        raise SystemExit("FAIL: " + message)
    checks += 1

for source in root.rglob("*.md"):
    for target in re.findall(r"\[[^\]]*\]\(([^)]+)\)", source.read_text()):
        if "://" not in target and not target.startswith("#"):
            check((source.parent / target.split("#")[0]).exists(), f"broken link: {source}: {target}")

edge = (root / "configs/EDGE1.cfg").read_text()
for vlan in (10, 20, 30, 99):
    check(f"interface GigabitEthernet0/0.{vlan}\n encapsulation dot1Q {vlan}\n ip address 10.20.{vlan}.1 255.255.255.0" in edge, f"gateway VLAN {vlan}")
for name, subnet, dns in (("STAFF", 10, "10.20.30.10"), ("GUEST", 20, "203.0.113.10")):
    pool = edge.split(f"ip dhcp pool {name}\n")[1].split(" exit")[0]
    check(f"network 10.20.{subnet}.0 255.255.255.0" in pool and f"dns-server {dns}" in pool, f"DHCP {name}")
    check(f"ip dhcp excluded-address 10.20.{subnet}.1 10.20.{subnet}.99" in edge, "low DHCP exclusion")
    check(f"ip dhcp excluded-address 10.20.{subnet}.200 10.20.{subnet}.254" in edge, "high DHCP exclusion")
    acl = edge.split(f"ip access-list extended {name}-IN\n")[1].split(" exit")[0]
    check(acl.index("permit udp any eq bootpc any eq bootps") < acl.index("deny ip any"), "DHCP precedes deny")
    check(f"ip access-group {name}-IN in" in edge, "client ACL applied")
check(edge.index("permit tcp 10.20.10.0 0.0.0.255 host 10.20.30.10 eq www") < edge.index("deny ip any 10.0.0.0"), "staff exception precedes deny")
for sw, host in (("SW1", 2), ("SW2", 3)):
    config = (root / f"configs/{sw}.cfg").read_text()
    check(f"ip address 10.20.99.{host} 255.255.255.0" in config, f"{sw} management")
    for trunk in config.split("switchport mode trunk")[1:]:
        section = trunk.split(" exit")[0]
        check("switchport trunk native vlan 999" in section and "switchport trunk allowed vlan 10,20,30,99,999" in section, f"{sw} trunk")
check("ip nat inside source list 1 interface GigabitEthernet0/1 overload" in edge, "PAT configured")
check("ip route 0.0.0.0 0.0.0.0 198.51.100.1" in edge, "default route")
wan = ipaddress.ip_network("198.51.100.0/30")
check(ipaddress.ip_address("198.51.100.1") in wan.hosts() and ipaddress.ip_address("198.51.100.2") in wan.hosts(), "WAN hosts")
with (root / "evidence/results.csv").open(newline="") as stream:
    rows = list(csv.DictReader(stream))
check([r["test_id"] for r in rows] == [f"T{i:02}" for i in range(1, 16)], "15 unique ordered tests")
for row in rows:
    check(row["status"] in {"NOT RUN", "PASS", "FAIL", "BLOCKED"}, "valid status")
    if row["status"] == "PASS":
        check(bool(row["actual_result"] and row["executed_at"] and row["evidence_path"]), "PASS requires actual evidence fields")
incident = (root / "docs/04-troubleshooting.md").read_text().split("## INC-003")[1]
inject, restore = incident.split("Restore on EDGE1:")
check("no ip route 0.0.0.0 0.0.0.0 198.51.100.1" in inject, "route fault removes default")
check("\n" + "ip route 0.0.0.0 0.0.0.0 198.51.100.1" in restore, "route recovery restores default")
print(f"PASS: {checks} static consistency checks. No simulator or network tests executed.")
