# IOS configuration references

The 12 files below contain IOS configuration excerpts reconstructed from the recorded CLI commands. Each file groups the commands by device, beginning in global configuration mode. Interface identifiers follow the [lab port map](../lab/addressing.md).

| Role | Devices | Configuration scope |
|---|---|---|
| Customer access | [SW-CUST-A](SW-CUST-A.cfg), [SW-CUST-B](SW-CUST-B.cfg) | Access ports and local trunks |
| Customer edge | [CE-A](CE-A.cfg), [CE-B](CE-B.cfg) | Subinterfaces and eBGP advertisements |
| Provider edge | [PE-A](PE-A.cfg), [PE-B](PE-B.cfg) | CE-facing VRFs and VPNv4 peers |
| Transit | [P1](P1.cfg), [P2](P2.cfg) | OSPF and LDP |
| Cloud edge | [PE-CLOUD](PE-CLOUD.cfg) | VRF-specific static routes and redistribution |
| Transit switch | [SW-CLOUD-TRANSIT](SW-CLOUD-TRANSIT.cfg) | VLANs 901 and 902 |
| Workload switches | [C-CORE-01](C-CORE-01.cfg), [C-CORE-02](C-CORE-02.cfg) | Firewall, inter-switch and ESXi trunks |

PE-CLOUD uses `redistribute static` under each VRF address family. Each VRF contains three static workload routes. See [firewall design](../docs/security.md) for the PAN-OS settings documented in the screenshots.
