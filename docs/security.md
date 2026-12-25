# Firewall policy and high availability

The active firewall terminates the provider transit VLANs on ethernet1/1 and the workload VLANs on ethernet1/2. Each tenant has a separate virtual router and a distinct set of security zones.

## Access rules

The following five rules apply separately to each tenant. The database tier uses the APP zone.

| Source | Destination | Traffic | Action |
|---|---|---|---|
| Customer user subnet | Web subnet | Web browsing and ping | Allow |
| Web server | Database server | TCP/3306 | Allow |
| Management server | Web and database servers | SSH | Allow |
| Customer user subnet | Database and management networks | Any | Deny |
| Web server | Management server | Any | Deny |

![Ten Palo Alto rules covering both tenants](evidence/rules.png)

The database rule matches the TCP/3306 service. The management rule matches SSH initiated by the management host. A new connection in the reverse direction matches a separate deny rule, as shown in the [Tenant A traffic logs](validation.md#ssh-policy-enforcement).

## Firewall failover

HA group 10 operates in active/passive mode with preemption enabled. PA-CLOUD-01 has priority 50 and PA-CLOUD-02 has priority 100. HA1 carries control traffic over 10.255.250.0/30. HA2 carries session and state updates.

| Stage | PA-CLOUD-01 | PA-CLOUD-02 |
|---|---|---|
| Normal operation | Active | [Passive](evidence/standby.png) |
| Manual suspension of PA-CLOUD-01 | [Suspended by administrator](evidence/suspend.png) | [Active](evidence/takeover.png) |
| Recovery | [Active](evidence/restored.png) | [Passive](evidence/peer-restored.png) |

The state transitions confirm that PA-CLOUD-02 assumed the active role during suspension and that PA-CLOUD-01 resumed it after recovery.

[Network architecture](architecture.md) · [Project overview](../README.md)
