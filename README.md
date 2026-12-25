# Multi-Tenant Cloud Provider over MPLS L3VPN

**Meshal Hussain Alossaimi** · Network engineering lab · Two weeks

Two enterprise sites connect to their respective web, database and management servers through a shared MPLS backbone. Each customer has a separate routing table at the provider edge, a dedicated transit VLAN at the data center and three workload VLANs on the same VMware ESXi host.

## Network topology

[![PNETLab topology showing both customer sites, the five-router provider backbone, the Palo Alto firewall pair and the ESXi uplink](diagrams/pnetlab.webp)](diagrams/pnetlab.webp)

[Open the original PNETLab screenshot](diagrams/pnetlab.webp) · [Interface and IP address plan](lab/addressing.md)

The deployed ESXi connection runs from `C-CORE-01 Gi0/2` through `Cloud1 / pnet1` and the VMware Workstation LAN segment `CLOUD-TRUNK` to `vmnic1`. The diagram's VMnet9 and vmnic2 labels refer to an earlier layout. The workload trunk carries VLANs 110, 120, 130, 210, 220 and 230.

## Routing and access control

| Parameter | Customer A | Customer B |
|---|---|---|
| Customer AS | 65100 | 65200 |
| Provider VRF | CUST-A | CUST-B |
| Route target | 65000:10 | 65000:20 |
| Cloud transit | VLAN 901 | VLAN 902 |
| Firewall virtual router | VR-CUST-A | VR-CUST-B |
| Web, database and management VLANs | 110, 120, 130 | 210, 220, 230 |

The provider operates AS 65000. OSPF supplies backbone reachability, LDP distributes transport labels, and MP-BGP exchanges VPNv4 routes between the provider edge routers. An active/passive Palo Alto pair routes traffic between workload VLANs and enforces each tenant's access rules.

## Recorded results

- **Routing.** [PE-CLOUD route tables](docs/validation.md) show three customer site prefixes and three static workload routes per VRF.
- **Access control.** [Firewall logs](docs/validation.md#ssh-policy-enforcement) show permitted SSH sessions from Tenant A's management server to the web and database servers. The firewall denied a new SSH connection from the web server to management.
- **Failover.** [HA state captures](docs/security.md#firewall-failover) show PA-CLOUD-02 taking the active role when PA-CLOUD-01 was suspended. The preferred role assignment returned after recovery.

## Technical documentation

| Document | Coverage |
|---|---|
| [Network architecture](docs/architecture.md) | Tenant separation, traffic flow and return routing |
| [Implementation](docs/implementation.md) | Provider transport, VPNv4, ESXi port groups and guest services |
| [Device configurations](configurations/README.md) | IOS configuration references for 12 routers and switches |
| [Firewall policy](docs/security.md) | Application rules, traffic direction and HA states |
| [VLAN troubleshooting](docs/troubleshooting.md) | ESXi tagging issue and resolution |

## Lab environment

VMware Workstation hosted PNETLab and nested ESXi on a Windows 11 system with an AMD Ryzen 7 processor, 32 GB of RAM and 1 TB of storage. ESXi hosted six Ubuntu servers and two Windows test endpoints.
