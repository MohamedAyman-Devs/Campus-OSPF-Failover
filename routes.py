"""Recompute shortest paths after each single link failure."""
from heapq import heappop, heappush

LINKS = [
    ("Campus", "CoreA", 2),
    ("Campus", "CoreB", 5),
    ("CoreA", "CoreB", 1),
    ("CoreA", "Edge", 6),
    ("CoreB", "Edge", 2),
    ("Edge", "ISP", 1),
]


def route(links, source="Campus", target="ISP"):
    graph = {}
    for a, b, cost in links:
        if cost <= 0:
            raise ValueError("Link costs must be positive")
        graph.setdefault(a, []).append((b, cost))
        graph.setdefault(b, []).append((a, cost))
    queue = [(0, (source,))]
    visited = set()
    while queue:
        cost, path = heappop(queue)
        node = path[-1]
        if node in visited:
            continue
        visited.add(node)
        if node == target:
            return cost, path
        for neighbor, weight in graph.get(node, []):
            if neighbor not in visited:
                heappush(queue, (cost + weight, path + (neighbor,)))
    return None


def scenarios(links):
    yield "Healthy", route(links)
    for i, (a, b, _) in enumerate(links):
        yield f"{a} - {b}", route(links[:i] + links[i + 1:])


if __name__ == "__main__":
    for failure, result in scenarios(LINKS):
        detail = "unreachable"
        if result is not None:
            cost, path = result
            detail = f"{cost:>3}   " + " -> ".join(path)
        print(f"{failure:20} {detail}")
