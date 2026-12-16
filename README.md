# Can the campus survive a link failure?

[Open the Cisco Packet Tracer lab](packet-tracer/) · [Download the .pkt file](packet-tracer/Campus-OSPF.pkt?raw=true) · [Router configurations](packet-tracer/configs/)

Five of six single-link outages preserve connectivity. Both core routers share one exit, so a failure between Edge and ISP disconnects the entire campus.

```mermaid
graph LR
    Campus ---|2| CoreA
    Campus ---|5| CoreB
    CoreA ---|1| CoreB
    CoreA ---|6| Edge
    CoreB ---|2| Edge
    Edge ---|1| ISP
```

| Failed link | Lowest cost | Impact |
| --- | ---: | --- |
| None | 6 | Normal route through both cores |
| Campus to CoreA | 8 | Enter via CoreB |
| Campus to CoreB | 6 | Unchanged |
| CoreA to CoreB | 8 | Enter via CoreB |
| CoreA to Edge | 6 | Unchanged |
| CoreB to Edge | 9 | Exit via CoreA |
| Edge to ISP | — | Unreachable |

## Run locally

Python 3.12 and the standard library are sufficient.

```sh
python routes.py
python -m unittest
```

The script removes one undirected link at a time, then runs Dijkstra’s algorithm from Campus to ISP. Costs are positive administrative weights. This models the shortest-path calculation used in link-state routing. It omits OSPF neighbor discovery, convergence timing and equal-cost load balancing.

## Try a second exit

Add `("CoreB", "ISP", 7)` to a copy of LINKS and pass it to scenarios(). The original route still costs 6. When Edge loses its ISP link, the alternate route costs 10.
