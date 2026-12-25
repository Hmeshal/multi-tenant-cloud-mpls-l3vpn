# ESXi VLAN tagging

## Incident

During a single-VLAN connectivity test, the web VM could not reach its default gateway at 172.16.10.1. The ESXi port group applied an 802.1Q tag while the upstream switch port operated in access mode.

## Resolution

For the isolated test, C-CORE-01 Gi0/2 was assigned to access VLAN 110 and the ESXi port group VLAN ID was set to 0. ESXi then sent untagged frames, and the switch assigned them to VLAN 110.

The six-VLAN deployment uses a different configuration. Gi0/2 operates as a trunk and each ESXi port group specifies the corresponding VLAN ID.

| Setting | Single-VLAN diagnostic test | Deployed configuration |
|---|---|---|
| Gi0/2 mode | Access | 802.1Q trunk |
| Switch VLANs | 110 | 110, 120, 130, 210, 220, 230 |
| Tenant A web port group ID | 0 | 110 |
| Frames on the uplink | Untagged | Tagged by ESXi |

## Diagnostic procedure

1. Check the VM adapter assignment against the [port group inventory](evidence/groups.png).
2. Compare the VLAN ID with the allowed list on [C-CORE-01](../configurations/C-CORE-01.cfg).
3. Verify that Cloud1 and the ESXi adapter share CLOUD-TRUNK in VMware Workstation.
4. Check the [vSwitch-CLOUD uplink](evidence/uplink.png) and inspect the guest ARP entry for the gateway before tracing routed traffic.

[Project overview](../README.md)
