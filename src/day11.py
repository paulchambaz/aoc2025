import math
from collections import defaultdict, deque
from itertools import pairwise

import numpy as np


def part1(lines: list[str]) -> int:
    graph = defaultdict(list)
    for line in lines:
        source, targets = line.split(":")
        targets = targets.split()
        graph[source].extend(targets)
    nodes = set().union(graph.keys(), *graph.values())
    node_id = {node: i for i, node in enumerate(nodes)}
    n = len(nodes)

    adj = [[] for _ in range(n)]
    in_degree = np.zeros(n, dtype=np.int64)
    for source, targets in graph.items():
        sid = node_id[source]
        for target in targets:
            tid = node_id[target]
            adj[sid].append(tid)
            in_degree[tid] += 1

    topological_order = []
    queue = deque(np.where(in_degree == 0)[0])
    while queue:
        node = queue.popleft()
        topological_order.append(node)
        for neighbor in adj[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    def count_paths(start: str, end: str) -> int:
        dp = np.zeros(n, dtype=int)
        dp[node_id[end]] = 1

        start_id = topological_order.index(node_id[start])
        end_id = topological_order.index(node_id[end])

        for i in range(end_id - 1, start_id - 1, -1):
            node = topological_order[i]
            if adj[node]:
                dp[node] = np.sum(dp[adj[node]])

        return int(dp[node_id[start]])

    return count_paths("you", "out")


def part2(lines: list[str]) -> int:
    graph = defaultdict(list)
    for line in lines:
        source, targets = line.split(":")
        targets = targets.split()
        graph[source].extend(targets)
    nodes = set().union(graph.keys(), *graph.values())
    node_id = {node: i for i, node in enumerate(nodes)}
    n = len(nodes)

    adj = [[] for _ in range(n)]
    in_degree = np.zeros(n, dtype=int)
    for source, targets in graph.items():
        sid = node_id[source]
        for target in targets:
            tid = node_id[target]
            adj[sid].append(tid)
            in_degree[tid] += 1

    topological_order = []
    queue = deque(np.where(in_degree == 0)[0])
    while queue:
        node = queue.popleft()
        topological_order.append(node)
        for neighbor in adj[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    def count_paths(start: str, end: str) -> int:
        dp = np.zeros(n, dtype=int)
        dp[node_id[end]] = 1

        start_id = topological_order.index(node_id[start])
        end_id = topological_order.index(node_id[end])

        for i in range(end_id - 1, start_id - 1, -1):
            node = topological_order[i]
            if adj[node]:
                dp[node] = np.sum(dp[adj[node]])

        return int(dp[node_id[start]])

    ordered_stops = sorted(
        ["dac", "fft"], key=lambda node: topological_order.index(node_id[node])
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
