# Validation evidence

## 1. Which routes reached PE-CLOUD?

The two captures below show different BGP-learned customer networks and different static next hops for hosted networks. They document the routing state at capture time. An application test is still useful to demonstrate the behavior a customer sees.

### CUST-A

![Customer A routes through 10.255.255.1 and cloud routes via 10.10.91.2](evidence/cust-a.png)

### CUST-B

![Customer B routes through 10.255.255.4 and cloud routes via 10.10.92.2](evidence/cust-b.png)

## 2. Does direction matter for SSH?

The original traffic log captures split the address and action columns across two images for each test.

### Management to web and database

The management VM at 172.16.30.10 initiated SSH to 172.16.10.10 and 172.16.20.10. The firewall matched ALLOW-A-MGMT-TO-SERVERS.

![Management source and server destinations](evidence/ssh-0.png)

![TCP port 22 allowed by management rule](evidence/ssh-1.png)

### Web to management

The web VM at 172.16.10.10 initiated a new connection to 172.16.30.10. The firewall logged policy-deny under DENY-A-WEB-TO-MGMT. This test concerns traffic within Tenant A.

![Web to management connection attempts](evidence/ssh-2.png)

![Port 22 denied by web to management rule](evidence/ssh-3.png)

## 3. Evidence still to collect

| Test | Evidence to add |
|---|---|
| Each customer to its own web server | Client address, target and HTTP response |
| Each customer to the other tenant's web server | Attempt and corresponding routing or firewall evidence |
| Web to database | TCP/3306 connection result from the web server |
| Application continuity during firewall failover | Timestamped client requests before, during and after the role change |

See the [firewall role transition](security.md) for the captured HA states. Client continuity remains unmeasured.
