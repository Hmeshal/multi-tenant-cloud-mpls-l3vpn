# Network architecture

## Customer routing domains

Each customer edge router advertises its three site networks to the local provider edge over eBGP. PE-A and PE-B associate the access circuits with CUST-A and CUST-B respectively. P1 and P2 forward labeled traffic across the provider core. PE-CLOUD terminates both VPNs at the data center.

| Routing parameter | Customer A | Customer B |
|---|---|---|
| RD | 65000:10 | 65000:20 |
| RT for import and export | 65000:10 | 65000:20 |
| Cloud transit | VLAN 901 · 10.10.91.0/30 | VLAN 902 · 10.10.92.0/30 |
| Firewall virtual router | VR-CUST-A | VR-CUST-B |

The route distinguisher gives each VPNv4 prefix a unique identity. The import route target determines which VPN routes enter each VRF. These values match numerically in this design but serve separate purposes.

## Forward and return paths

For a request from 192.168.10.0/24 to the Tenant A web server, the forwarding path follows four routing decisions.

1. CE-A forwards the web prefix toward PE-A. PE-A looks up the destination in CUST-A and forwards the traffic across the MPLS core toward PE-CLOUD.
2. PE-CLOUD resolves 172.16.10.0/24 through 10.10.91.2 on VLAN 901.
3. The active firewall evaluates the connection in VR-CUST-A. Permitted traffic leaves on VLAN 110 and reaches the web VM through the ESXi port group.
4. The web server sends its reply to 172.16.10.1. The firewall routes 192.168.10.0/24 back through 10.10.91.1. PE-CLOUD uses the BGP route via PE-A.

## Workload placement

| Service | Tenant A | Tenant B |
|---|---|---|
| Nginx | VLAN 110 · 172.16.10.10 | VLAN 210 · 172.17.10.10 |
| MariaDB | VLAN 120 · 172.16.20.10 | VLAN 220 · 172.17.20.10 |
| SSH management | VLAN 130 · 172.16.30.10 | VLAN 230 · 172.17.30.10 |

Each workload subnet uses a /24 prefix. The firewall owns the .1 gateway address on each VLAN, so connections between tiers pass through the firewall. The database networks use the APP zones.

## Virtual switching and redundancy

C-CORE-01 Gi0/2 connects to Cloud1 (pnet1) in PNETLab. The PNETLab and ESXi virtual adapters share the CLOUD-TRUNK LAN segment in VMware Workstation. Within ESXi, vmnic1 connects the trunk to vSwitch-CLOUD. Temporary internet adapters used for package installation were disconnected after setup.

The firewall pair connects to separate core switches. When PA-CLOUD-02 is active, traffic crosses the inter-switch trunk to reach the ESXi uplink on C-CORE-01. The design provides firewall redundancy with a single ESXi host and [one workload uplink](evidence/uplink.png).

[IP addressing and wiring](../lab/addressing.md) · [Project overview](../README.md)
