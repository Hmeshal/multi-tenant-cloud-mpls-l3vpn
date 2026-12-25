# Implementation walkthrough

Use the [port map](../lab/addressing.md) and [configuration index](../configurations/README.md) together. This walkthrough records the lab build order. The evidence links open captures extracted from my project notes.

## 1. Establish the provider transport

I advertised provider loopbacks and point-to-point networks in OSPF area 0. P1 saw all four expected neighbors. A ping sourced from PE-A's loopback reached PE-CLOUD's loopback five times out of five. This established the IP path before testing label forwarding.

[Neighbors](evidence/ospf-neighbors.png) · [Learned routes](evidence/ospf-routes.png) · [Loopback ping](evidence/loopback.png)

I enabled MPLS on the links between provider routers and used Loopback0 for LDP. On P1, the forwarding table shows label operations and outgoing interfaces. Customer access links carry ordinary IP traffic.

[LDP neighbors](evidence/ldp.png) · [Label forwarding](evidence/labels.png) · [PE-A interfaces](evidence/mpls-interfaces.png)

## 2. Exchange tenant routes

The CE routers advertise three local subnets each. On PE-A and PE-B the CE-facing interface belongs to the corresponding VRF. The three PE routers exchange VPNv4 routes using loopback sessions and send extended communities.

For example, PE-CLOUD learns 192.168.10.0/24 with next hop 10.255.255.1 and RT 65000:10. The corresponding B route is 192.168.110.0/24 via 10.255.255.4 with RT 65000:20. In the reverse direction, PE-CLOUD redistributes the three cloud static routes per VRF.

[VRFs](evidence/vrfs.png) · [VPNv4 peers](evidence/vpnv4.png) · [VPNv4 table](evidence/bgp-table.png) · [A route](evidence/rt-a.png) · [B route](evidence/rt-b.png)

## 3. Trace the intended web path

For a request from Customer A to 172.16.10.10, CE-A forwards toward PE-A. The PE uses CUST-A to reach PE-CLOUD over the MPLS core. PE-CLOUD forwards the web subnet via 10.10.91.2 on VLAN 901. The active firewall checks the web policy and forwards allowed traffic on VLAN 110. The return path uses the firewall route for 192.168.10.0/24 via 10.10.91.1. See [validation](validation.md) for the limits of the captured application evidence.

## 4. Attach the ESXi workloads

The trunk enters vSwitch-CLOUD on vmnic1. I mapped PG-A-VLAN110, PG-A-DB and PG-A-MGMT to VLANs 110, 120 and 130. PG-B-WEB-210, PG-B-DB and PG-B-MGMT use 210, 220 and 230. The web port groups also hosted the Windows test endpoints.

[Port groups](evidence/groups.png) · [Single uplink](evidence/uplink.png) · [Eight VMs](evidence/inventory.png)

## 5. Check guest services

| Service | Tenant A | Tenant B |
|---|---|---|
| Nginx | [Status](evidence/nginx-a.png) | [Status](evidence/nginx-b.png) |
| MariaDB | [Status](evidence/mariadb-a.png) and [listener](evidence/db-port-a.png) | [Status](evidence/mariadb-b.png) and [listener](evidence/db-port-b.png) |
| SSH | [Status](evidence/ssh-a.png) | [Status](evidence/ssh-b.png) |

A listening socket confirms the local service is ready. A separate test from the intended client is needed to demonstrate reachability across the firewall.
