# Troubleshooting notes

## VLAN tagging during ESXi integration

During an early single-VLAN test, the VM could not reach its gateway. The upstream access port and ESXi port group disagreed on tagging. For that test I used an access port in VLAN 110 with port group VLAN ID 0 so that ESXi sent untagged traffic.

The final design carries six VLANs. C-CORE-01 Gi0/2 is a trunk and the ESXi port groups apply their own VLAN IDs. Applying the earlier workaround to the final setup would remove the intended tags.

## How to isolate a failed web request

| Check | What to look for | Next step |
|---|---|---|
| Source interface | The guest selects its tenant interface for the destination | Disconnect temporary internet adapters and recheck the route |
| CE routing | The customer's own web prefix is present | Check CE advertisements and imported VPNv4 routes |
| PE-CLOUD | The VRF has the correct static next hop and site return route | Check VLAN 901 or 902 and the firewall virtual router |
| Firewall | Correct source and destination zones, action and return traffic | Compare the matching rule with the [policy table](security.md) |
| ESXi | Port group tag agrees with the allowed trunk VLANs | Check vmnic1, CLOUD-TRUNK and the VM adapter |
| Server | Service bound to the correct address and port | Compare local listener output with the remote application result |

A timeout by itself cannot identify the device that stopped the flow. Record the source, destination, protocol and time before correlating logs.
