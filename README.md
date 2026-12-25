# Multi-Tenant Cloud Provider over MPLS L3VPN

I built this two-week lab to answer a practical question. How can two customers reach their own hosted servers through the same provider backbone and ESXi host while keeping their routes and access permissions separate?

I used MPLS L3VPN to separate customer routes, Palo Alto firewalls to control traffic between networks, and VLAN-backed ESXi port groups to connect each workload to its tenant network.

## How a customer reaches the cloud

![Routing from both sites through the MPLS core to the tenant workloads](diagrams/topology.svg)

[Editable draw.io topology](diagrams/topology.drawio) · [Wiring and addressing](lab/addressing.md) · [Device configurations](configurations/README.md)

This is a logical view. The two transit VLANs pass through a shared transit switch. The firewall pair provides the gateways for both tenants.

## What I verified

- **Routing.** The PE-CLOUD route tables show each customer's site prefixes and the corresponding cloud networks in separate VRFs.
- **Access control.** The firewall allowed SSH from Tenant A's management VM to its web and database VMs. It denied SSH initiated by the web VM toward management.
- **Firewall failover.** Suspending the active firewall triggered a role change. The lab still depends on a single ESXi uplink.

[Explore the lab design](docs/architecture.md) · [Inspect the routing and firewall evidence](docs/validation.md)

[Implementation guide](docs/implementation.md) · [Security policies](docs/security.md) · [Troubleshooting](docs/troubleshooting.md)

## Lab environment

I ran PNETLab and nested VMware ESXi as VMs in VMware Workstation on a Windows 11 laptop with an AMD Ryzen 7 processor, 32 GB of RAM and 1 TB of storage. ESXi hosted six Ubuntu servers and two Windows test endpoints.

This repository documents a personal lab. The screenshots are from the lab, and the repository does not include vendor images or complete device configuration backups.

Meshal Hussain Alossaimi

## Repository checks

Run `python tests/check.py` with Python 3 to check links, diagrams and selected configuration values offline. Live device behavior requires the lab.
