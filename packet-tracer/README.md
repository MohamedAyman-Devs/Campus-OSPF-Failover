# Campus OSPF failover lab

[Download Campus-OSPF.pkt](Campus-OSPF.pkt) and open the raw file in Cisco Packet Tracer 9.0.1. Five Cisco 2911 routers run OSPF process 1 in area 0. The ISP is a simulated router in the same lab. PC10 and PC20 are on passive LAN interfaces.

```mermaid
graph LR
 PC10 --- Campus
 Campus ---|2| CoreA
 Campus ---|5| CoreB
 CoreA ---|1| CoreB
 CoreA ---|6| Edge
 CoreB ---|2| Edge
 Edge ---|1| ISP
 ISP --- PC20
```

## Reproduce a failure

1. Wait for OSPF convergence. On Campus run `enable`, `show ip ospf neighbor` and `show ip route 192.168.20.0`. Expect two FULL neighbors and a route via 10.0.1.2.
2. On PC10 open Desktop → Command Prompt. Run `ping 192.168.20.10` twice to allow ARP resolution, then `tracert 192.168.20.10`.
3. On Campus from privileged EXEC mode, disable only the lab port facing CoreA.

```text
configure terminal
interface GigabitEthernet0/0
shutdown
end
show ip route 192.168.20.0
```

4. After convergence, repeat the PC10 tests. Expect the next hop to change to 10.0.2.2 and the path to skip CoreA. A shorter hop count can still have a higher OSPF cost.
5. Restore the link before trying another row.

```text
configure terminal
interface GigabitEthernet0/0
no shutdown
end
show ip ospf neighbor
```

## Addressing and expected results

The first router uses .1 and the second .2 in every /30. Shut down the first port in a row to simulate that outage. The Python model measures cost to ISP. The Campus route to the PC20 subnet adds 1 for the ISP LAN interface, giving 7 when healthy.

| First port | Second port | Subnet | Cost | Cost to ISP after loss |
|---|---|---|---:|---:|
| Campus G0/0 | CoreA G0/0 | 10.0.1.0/30 | 2 | 8 |
| Campus G0/1 | CoreB G0/0 | 10.0.2.0/30 | 5 | 6 |
| CoreA G0/1 | CoreB G0/1 | 10.0.3.0/30 | 1 | 8 |
| CoreA G0/2 | Edge G0/0 | 10.0.4.0/30 | 6 | 6 |
| CoreB G0/2 | Edge G0/1 | 10.0.5.0/30 | 2 | 9 |
| Edge G0/2 | ISP G0/0 | 10.0.6.0/30 | 1 | Unreachable |

| Endpoint | Address | Gateway | Router port |
|---|---|---|---|
| PC10 | 192.168.10.10/24 | 192.168.10.1 | Campus G0/2 |
| PC20 | 192.168.20.10/24 | 192.168.20.1 | ISP G0/1 |

## Verification scope

The file was generated offline with packet-tracer-pkt-format 0.4.1. After decoding it, all eight cable pairs, interface addressing, gateways, startup and running configurations, and routing costs were checked against the [Python model](../routes.py). The table gives calculated expectations. Interactive Packet Tracer convergence and ping tests remain unverified.

[Router configurations](configs/)
