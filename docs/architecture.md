# Network design

## Provider network

Each customer edge router peers with its provider edge router over eBGP. Inside AS 65000, OSPF area 0 provides reachability between router loopbacks, LDP distributes transport labels, and MP-BGP exchanges VPNv4 routes between provider edge routers.

| Parameter | Customer A | Customer B |
|---|---|---|
| VRF | CUST-A | CUST-B |
| Route distinguisher | 65000:10 | 65000:20 |
| Import and export route target | 65000:10 | 65000:20 |
| Site user subnet | 192.168.10.0/24 | 192.168.110.0/24 |
| Cloud transit | VLAN 901 · 10.10.91.0/30 | VLAN 902 · 10.10.92.0/30 |
| Firewall virtual router | VR-CUST-A | VR-CUST-B |

The route distinguisher makes VPNv4 prefixes unique. Each VRF imports routes matching its route target. At the cloud edge, PE-CLOUD uses the firewall's .2 transit address as the next hop for the tenant subnets. The firewall points customer site routes back to .1 on the same transit network.

## Workload placement

| Role | Tenant A | Tenant B |
|---|---|---|
| Nginx web server | VLAN 110 · 172.16.10.10 | VLAN 210 · 172.17.10.10 |
| MariaDB database | VLAN 120 · 172.16.20.10 | VLAN 220 · 172.17.20.10 |
| SSH management | VLAN 130 · 172.16.30.10 | VLAN 230 · 172.17.30.10 |

Each subnet uses a /24 prefix and the firewall's .1 interface as its gateway. Placing the gateways on the firewall lets me apply access rules when traffic crosses from one tier to another.

## Connecting PNETLab to nested ESXi

I connected C-CORE-01 Gi0/2 to Cloud1 (pnet1) in PNETLab. In VMware Workstation, I attached the PNETLab and ESXi VM adapters to the same LAN segment, CLOUD-TRUNK. Inside ESXi, vmnic1 connects that trunk to vSwitch-CLOUD. Each tenant port group supplies its VLAN ID.

I temporarily attached a second interface for internet access during package installation. I disconnected those interfaces after setup. Earlier installation captures may still show the temporary 192.168.201.0/24 network.

## Scope and limitations

The firewall pair protects against a firewall role failure. PE-CLOUD, the transit switch, the ESXi host and its single cloud uplink remain individual failure points. Shared services on VLAN 900 and infrastructure management on VLAN 999 were planned but not implemented. Tenant management VLANs 130 and 230 were implemented.
