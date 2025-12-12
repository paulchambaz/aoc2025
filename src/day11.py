import math
from collections import defaultdict, deque
from itertools import pairwise


def part1(lines: list[str]) -> int:
    graph = defaultdict(list)
    graph["out"] = []
    for line in lines:
        source, targets = line.split(":")
        targets = targets.split()
        graph[source].extend(targets)

    nodes = set(graph.keys())
    for targets in graph.values():
        nodes.update(targets)

    in_degree = defaultdict(int)
    for _, targets in graph.items():
        for target in targets:
            in_degree[target] += 1

    topological_order = []
    queue = deque([node for node in nodes if in_degree[node] == 0])
    while queue:
        node = queue.popleft()
        topological_order.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    def count_paths(start: str, end: str) -> int:
        dp = defaultdict(int)
        dp[end] = 1

        start_id = topological_order.index(start)
        end_id = topological_order.index(end)

        for i in range(end_id - 1, start_id - 1, -1):
            node = topological_order[i]
            if graph[node]:
                dp[node] = sum(dp[neighbor] for neighbor in graph[node])

        return dp[start]

    return count_paths("you", "out")


def part2(lines: list[str]) -> int:
    graph = defaultdict(list)
    graph["out"] = []
    for line in lines:
        source, targets = line.split(":")
        targets = targets.split()
        graph[source].extend(targets)

    nodes = set(graph.keys())
    for targets in graph.values():
        nodes.update(targets)

    in_degree = defaultdict(int)
    for targets in graph.values():
        for target in targets:
            in_degree[target] += 1

    topological_order = []
    queue = deque([node for node in nodes if in_degree[node] == 0])
    while queue:
        node = queue.popleft()
        topological_order.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    def count_paths(start: str, end: str) -> int:
        dp = defaultdict(int)
        dp[end] = 1

        start_id = topological_order.index(start)
        end_id = topological_order.index(end)

        for i in range(end_id - 1, start_id - 1, -1):
            node = topological_order[i]
            if graph[node]:
                dp[node] = sum(dp[neighbor] for neighbor in graph[node])

        return dp[start]

    ordered_stops = sorted(
        ["dac", "fft"], key=lambda node: topological_order.index(node)
    )

    full_sequence = ["svr", *ordered_stops, "out"]
    return math.prod(count_paths(a, b) for a, b in pairwise(full_sequence))


def test_part1() -> None:
    lines = [
        "aaa: you hhh",
        "you: bbb ccc",
        "bbb: ddd eee",
        "ccc: ddd eee fff",
        "ddd: ggg",
        "eee: out",
        "fff: out",
        "ggg: out",
        "hhh: ccc fff iii",
        "iii: out",
    ]
    assert part1(lines) == 5


def test_part2() -> None:
    lines = [
        "svr: aaa bbb",
        "aaa: fft",
        "fft: ccc",
        "bbb: tty",
        "tty: ccc",
        "ccc: ddd eee",
        "ddd: hub",
        "hub: fff",
        "eee: dac",
        "dac: fff",
        "fff: ggg hhh",
        "ggg: out",
        "hhh: out",
    ]
    assert part2(lines) == 2
