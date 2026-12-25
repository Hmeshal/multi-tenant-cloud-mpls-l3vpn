# Routing and firewall verification

## PE-CLOUD routing tables

Each VRF contains three BGP routes to customer networks and three static routes to hosted networks. The tables below show how the next hop changes with the tenant.

| VRF | Site networks learned through BGP | BGP next hop | Workload next hop |
|---|---|---|---|
| CUST-A | 192.168.10.0/24, 192.168.20.0/24, 192.168.30.0/24 | 10.255.255.1 | 10.10.91.2 |
| CUST-B | 192.168.110.0/24, 192.168.120.0/24, 192.168.130.0/24 | 10.255.255.4 | 10.10.92.2 |

### CUST-A

![PE-CLOUD CUST-A routes via PE-A and VLAN 901](evidence/cust-a.png)

### CUST-B

![PE-CLOUD CUST-B routes via PE-B and VLAN 902](evidence/cust-b.png)

## SSH policy enforcement

Both cases used TCP port 22 within Tenant A. In each pair of captures, the first image identifies the source and destination. The second shows the action and matching rule.

### Management to web and database

The firewall permitted connections from 172.16.30.10 to 172.16.10.10 and 172.16.20.10 under `ALLOW-A-MGMT-TO-SERVERS`.

![Management source and server destinations](evidence/ssh-allow-addresses.png)

![TCP port 22 allowed by the management rule](evidence/ssh-allow-action.png)

### Web to management

The web server at 172.16.10.10 initiated a separate connection to 172.16.30.10. The firewall matched `DENY-A-WEB-TO-MGMT` and recorded `policy-deny`.

![Web server as source and management server as destination](evidence/ssh-deny-addresses.png)

![TCP port 22 denied by the web-to-management rule](evidence/ssh-deny-action.png)

[Firewall rules and HA state transitions](security.md) · [Project overview](../README.md)
