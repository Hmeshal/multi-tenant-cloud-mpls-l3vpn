# Firewall policy and failover

I placed the tenant gateways on the firewalls so traffic crossing workload VLANs passes through policy enforcement. VR-CUST-A and VR-CUST-B have separate route tables. The database VLANs use the APP zone names in the firewall.

## Policy review

The same pattern applies independently to each tenant. A and B use different addresses and zones.

| Initiator | Destination | Match | Action |
|---|---|---|---|
| Site users | Own web subnet | Web browsing and ping | Allow |
| Web VM | Own database VM | TCP/3306 service | Allow |
| Management VM | Own web and database VMs | SSH | Allow |
| Site users | Own database and management networks | Any | Deny |
| Web VM | Own management VM | Any | Deny |

![Tenant-specific policy rules](evidence/rules.png)

The web-to-database rule uses a port-based service. This alone does not identify the application. The two intra-tenant deny rules also do not establish a cross-tenant policy drop. A missing route in the source VRF can stop a packet before it reaches the firewall.

## Active/passive test

Group 10 used priority 50 for PA-CLOUD-01 and 100 for PA-CLOUD-02, with preemption enabled. HA1 carried control traffic on 10.255.250.0/30. HA2 synchronized runtime state.

1. The preferred firewall reported a [passive peer](evidence/standby.png).
2. After manual suspension, the second firewall showed [active](evidence/takeover.png) and reported the [first peer suspended](evidence/suspend.png).
3. After recovery, the first firewall returned to [active](evidence/restored.png) with the [peer passive](evidence/peer-restored.png).

This demonstrates a controlled role transition. The captures do not measure downtime or prove that an existing client session survived.
