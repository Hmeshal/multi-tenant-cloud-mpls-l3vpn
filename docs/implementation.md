# Network and service implementation

## Provider transport

OSPF process 1 advertises five /32 loopbacks and seven /30 backbone links in area 0. P1 formed four adjacencies. PE-A received five replies to five probes sent from 10.255.255.1 to the PE-CLOUD loopback at 10.255.255.5.

[OSPF neighbors](evidence/ospf-neighbors.png) · [Routes on PE-A](evidence/ospf-routes.png) · [Loopback ping](evidence/loopback.png)

Each provider router uses Loopback0 as its LDP identifier. MPLS runs on the links between provider routers. Customer access circuits carry IP traffic.

[LDP neighbors](evidence/ldp.png) · [P1 forwarding labels](evidence/labels.png) · [MPLS interfaces on PE-A](evidence/mpls-interfaces.png)

## VPN route exchange

PE-A, PE-B and PE-CLOUD exchange VPNv4 routes over loopback-based MP-BGP sessions. Each peer sends extended communities so the receiving PE can apply the route target import policy.

| Prefix at PE-CLOUD | Next hop | Route target | VPNv4 entry |
|---|---|---|---|
| 192.168.10.0/24 | 10.255.255.1 | 65000:10 | [CUST-A](evidence/rt-a.png) |
| 192.168.110.0/24 | 10.255.255.4 | 65000:20 | [CUST-B](evidence/rt-b.png) |

PE-CLOUD redistributes the three static workload routes in each VRF into BGP. The customer-facing PEs import the corresponding routes and advertise them to the customer routers.

[VRF interfaces](evidence/vrfs.png) · [VPNv4 peers](evidence/vpnv4.png) · [VPNv4 table](evidence/bgp-table.png)

## VMware ESXi

The six port groups on vSwitch-CLOUD assign VLAN tags to traffic from the guest adapters. Two Windows test endpoints share the web port groups with the Ubuntu web servers.

| Tier | Tenant A port group | VLAN | Tenant B port group | VLAN |
|---|---|---|---|---|
| Web | PG-A-VLAN110 | 110 | PG-B-WEB-210 | 210 |
| Database | PG-A-DB | 120 | PG-B-DB | 220 |
| Management | PG-A-MGMT | 130 | PG-B-MGMT | 230 |

![ESXi port group membership and VLAN IDs](evidence/groups.png)

[Virtual switch uplink](evidence/uplink.png) · [Virtual machine inventory](evidence/inventory.png)

## Guest services

The Ubuntu service records show Nginx, MariaDB and SSH running on their respective VMs. MariaDB listens on the database VLAN address of each tenant.

| Service | Tenant A | Tenant B |
|---|---|---|
| Nginx | [Service status](evidence/nginx-a.png) | [Service status](evidence/nginx-b.png) |
| MariaDB | [Service status](evidence/mariadb-a.png) | [Service status](evidence/mariadb-b.png) |
| TCP listener | [172.16.20.10:3306](evidence/db-port-a.png) | [172.17.20.10:3306](evidence/db-port-b.png) |
| SSH | [Service status](evidence/ssh-a.png) | [Service status](evidence/ssh-b.png) |

[Routing and firewall verification](validation.md) · [Project overview](../README.md)
