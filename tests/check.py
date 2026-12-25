"""Run python tests/check.py to audit the files in this repository.

Checks local links, screenshots, IP addresses, route targets and trunk VLANs.
No network connection or device access is involved.
"""
from pathlib import Path
import ipaddress
import re

if not __debug__:
    raise SystemExit("Run Python without -O so validation checks are enabled.")

root = Path(__file__).resolve().parents[1]
refs = set()
for doc in root.rglob("*.md"):
    for ref in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
        if "://" not in ref:
            path, _, anchor = ref.partition("#")
            target = (doc.parent / path).resolve()
            if anchor:
                headings = re.findall(r"^#+ (.+)$", target.read_text(encoding="utf-8"), re.M)
                assert anchor in [h.lower().replace(" ", "-") for h in headings], ref
            assert target.is_file(), (doc, ref)
            refs.add(target)
for capture in (root / "docs/evidence").glob("*.png"):
    assert capture in refs and capture.read_bytes().startswith(b"\x89PNG"), capture
topology = root / "diagrams/pnetlab.webp"
assert topology in refs and topology.read_bytes()[8:12] == b"WEBP"
cfg = {p.stem: p.read_text(encoding="utf-8") for p in (root / "configurations").glob("*.cfg")}
assert len(cfg) == 12
core = {}
for name, text in cfg.items():
    assert text.endswith("end\n") and "#" not in text
    assert not re.search(r"(?i)password|secret|private key|username|snmp-server", text)
    for addr in re.findall(r"ip address (10\.255\.1\.\d+) 255\.255\.255\.252", text):
        net = ipaddress.ip_interface(addr + "/30").network
        core.setdefault(net, set()).add(addr)
        assert f"network {net.network_address} 0.0.0.3 area 0" in text
        assert addr in (root / "lab/addressing.md").read_text(encoding="utf-8")
assert len(core) == 7
for net, ends in core.items():
    assert ends == {str(ip) for ip in net.hosts()}
cloud = cfg["PE-CLOUD"]
for site, octet, rt, subnet in [("A",16,10,91), ("B",17,20,92)]:
    for node in (cfg["PE-" + site], cloud):
        for op in ("import", "export"):
            assert f"route-target {op} 65000:{rt}" in node
    routes = [r for r in cloud.splitlines() if r.startswith("ip route vrf CUST-" + site)]
    assert len(routes) == 3
    for tier in [10,20,30]:
        assert f"ip route vrf CUST-{site} 172.{octet}.{tier}.0 255.255.255.0 10.10.{subnet}.2" in routes
for sw in ("C-CORE-01", "C-CORE-02"):
    assert "allowed vlan 110,120,130,210,220,230" in cfg[sw]
for device, text in cfg.items():
    if device.startswith("PE-"):
        assert text.count("send-community extended") == 2, device
    if device.startswith("CE-"):
        assert len(re.findall(r"network 192[.]168[.]\d+[.]0 mask 255[.]255[.]255[.]0", text)) == 3, device
assert "allowed vlan 901,902" in cfg["SW-CLOUD-TRANSIT"]
print("OK: local links, evidence, PNETLab image, device count, backbone links, route targets, cloud routes and VLANs")
