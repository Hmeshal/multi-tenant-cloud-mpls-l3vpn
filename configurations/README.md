# IOS configuration references

These 12 files reconstruct the configuration commands from the lab notes. Device prompts, repeated static routes and session wrappers were removed. Each file starts in global configuration mode and ends with `end`. They are partial references, not device backups. Review image-specific commands and interface names before reproducing this in an isolated lab. No live replay was performed.

| Role | Devices | What to inspect |
|---|---|---|
| Customer access | [SW-CUST-A](SW-CUST-A.cfg), [SW-CUST-B](SW-CUST-B.cfg) | Access ports and local trunks |
| Customer edge | [CE-A](CE-A.cfg), [CE-B](CE-B.cfg) | Subinterfaces and eBGP advertisements |
| Provider edge | [PE-A](PE-A.cfg), [PE-B](PE-B.cfg) | CE-facing VRFs and VPNv4 peers |
| Transit | [P1](P1.cfg), [P2](P2.cfg) | OSPF and LDP |
| Cloud edge | [PE-CLOUD](PE-CLOUD.cfg) | VRF-specific static routes and redistribution |
| Transit switch | [SW-CLOUD-TRANSIT](SW-CLOUD-TRANSIT.cfg) | VLANs 901 and 902 |
| Workload switches | [C-CORE-01](C-CORE-01.cfg), [C-CORE-02](C-CORE-02.cfg) | Firewall, inter-switch and ESXi trunks |

The lab redistributes all static routes in each cloud VRF. Review that scope before adding any unrelated static routes. See [firewall design](../docs/security.md) for the PAN-OS settings documented in the screenshots.
