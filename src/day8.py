import heapq
import math

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components, minimum_spanning_tree
from sklearn.neighbors import kneighbors_graph


def part1(lines: list[str]) -> int:
    n = len(lines)
    points = np.array([[int(x) for x in line.split(",")] for line in lines])

    k = 10 if len(lines) == 20 else 1000
    graph = kneighbors_graph(points, n_neighbors=10, mode="distance").tocoo()
    mask = graph.row < graph.col
    edges = np.argpartition(graph.data[mask], k)[:k]
    rows, cols = graph.row[mask][edges], graph.col[mask][edges]

    circuits = coo_matrix((np.ones(len(rows)), (rows, cols)), (n, n))

    _, labels = connected_components(circuits)
    component_sizes = np.bincount(labels)
    return math.prod(heapq.nlargest(3, component_sizes))


def part2(lines: list[str]) -> int:
    points = np.array([list(map(int, line.split(","))) for line in lines])

    graph = kneighbors_graph(points, n_neighbors=5, mode="distance")

    mst = minimum_spanning_tree(graph).toarray()

    heaviest_edge = np.unravel_index(np.argmax(mst), mst.shape)
    return points[heaviest_edge[0]][0] * points[heaviest_edge[1]][0]


def test_part1() -> None:
    lines = [
        "162,817,812",
        "57,618,57",
        "906,360,560",
        "592,479,940",
        "352,342,300",
        "466,668,158",
        "542,29,236",
        "431,825,988",
        "739,650,466",
        "52,470,668",
        "216,146,977",
        "819,987,18",
        "117,168,530",
        "805,96,715",
        "346,949,466",
        "970,615,88",
        "941,993,340",
        "862,61,35",
        "984,92,344",
        "425,690,689",
    ]
    assert part1(lines) == 40


def test_part2() -> None:
    lines = [
        "162,817,812",
        "57,618,57",
        "906,360,560",
        "592,479,940",
        "352,342,300",
        "466,668,158",
        "542,29,236",
        "431,825,988",
        "739,650,466",
        "52,470,668",
        "216,146,977",
        "819,987,18",
        "117,168,530",
        "805,96,715",
        "346,949,466",
        "970,615,88",
        "941,993,340",
        "862,61,35",
        "984,92,344",
        "425,690,689",
    ]
    assert part2(lines) == 25272
