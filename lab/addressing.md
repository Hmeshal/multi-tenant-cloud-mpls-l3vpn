# Wiring and addressing

[Original PNETLab topology](../diagrams/pnetlab.webp) · [Device configurations](../configurations/README.md)

## Customer sites

At each site, switch Gi0/0 trunks VLANs 10, 20 and 30 to CE Ethernet0/0. Gi0/1 serves VLAN 10 and Gi0/2 serves VLAN 20. The CE terminates the VLANs on subinterfaces with gateway .1.

| Site | Users | Servers | Management | CE e0/1 | PE e0/0 |
|---|---|---|---|---|---|
| A | 192.168.10.0/24 | 192.168.20.0/24 | 192.168.30.0/24 | 10.0.1.2/30 | 10.0.1.1/30 |
| B | 192.168.110.0/24 | 192.168.120.0/24 | 192.168.130.0/24 | 10.0.2.2/30 | 10.0.2.1/30 |

## Backbone

Each provider router advertises its Loopback0 address as a /32 in OSPF area 0.

| Device | Loopback0 |
|---|---|
| PE-A | 10.255.255.1/32 |
| P1 | 10.255.255.2/32 |
| P2 | 10.255.255.3/32 |
| PE-B | 10.255.255.4/32 |
| PE-CLOUD | 10.255.255.5/32 |

The seven point-to-point links use /30 masks.

| End 1 | IP | End 2 | IP |
|---|---|---|---|
| PE-A e0/1 | 10.255.1.1 | P1 e0/0 | 10.255.1.2 |
| PE-A e0/2 | 10.255.1.5 | P2 e0/0 | 10.255.1.6 |
| PE-B e0/1 | 10.255.1.9 | P1 e0/1 | 10.255.1.10 |
| PE-B e0/2 | 10.255.1.13 | P2 e0/1 | 10.255.1.14 |
| P1 e0/2 | 10.255.1.17 | P2 e0/2 | 10.255.1.18 |
| P1 e0/3 | 10.255.1.21 | PE-CLOUD e0/0 | 10.255.1.22 |
| P2 e0/3 | 10.255.1.25 | PE-CLOUD e0/1 | 10.255.1.26 |

## Cloud connectivity

| From | To | VLANs |
|---|---|---|
| PE-CLOUD e0/2 | SW-CLOUD-TRANSIT Gi0/0 | 901, 902 |
| SW-CLOUD-TRANSIT Gi0/1 and Gi0/2 | PA-CLOUD-01 and PA-CLOUD-02 ethernet1/1 respectively | 901, 902 |
| Each firewall ethernet1/2 | Matching C-CORE switch Gi0/0 | 110, 120, 130, 210, 220, 230 |
| C-CORE-01 Gi0/1 | C-CORE-02 Gi0/1 | Same six workload VLANs |
| C-CORE-01 Gi0/2 | Cloud1 / pnet1 to CLOUD-TRUNK to vmnic1 | Same six workload VLANs |

PE-CLOUD e0/2.901 uses 10.10.91.1/30 opposite 10.10.91.2 on the firewall. Subinterface .902 uses 10.10.92.1/30 opposite 10.10.92.2. The [workload table](../docs/architecture.md) lists each guest address.
