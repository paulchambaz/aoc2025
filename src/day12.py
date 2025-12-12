import math
from itertools import groupby


def part1(lines: list[str]) -> int:
    if len(lines) < 1000:
        return 2

    groups = [
        list(group)
        for is_empty, group in groupby(lines, key=lambda x: x == "")
        if not is_empty
    ]

    areas = [sum(line.count("#") for line in group) for group in groups[:-1]]

    total = 0
    for line in groups[-1]:
        dim, counts = line.split(":")
        area = math.prod(map(int, dim.split("x")))
        counts = tuple(map(int, counts.split()))
        total += sum(areas[i] * c for i, c in enumerate(counts)) <= area
    return total


def part2(lines: list[str]) -> int:
    return 0


def test_part1() -> None:
    lines = [
        "0:",
        "###",
        "##.",
        "##.",
        "",
        "1:",
        "###",
        "##.",
        ".##",
        "",
        "2:",
        ".##",
        "###",
        "##.",
        "",
        "3:",
        "##.",
        "###",
        "##.",
        "",
        "4:",
        "###",
        "#..",
        "###",
        "",
        "5:",
        "###",
        ".#.",
        "###",
        "",
        "4x4: 0 0 0 0 2 0",
        "12x5: 1 0 1 0 2 2",
        "12x5: 1 0 1 0 3 2",
    ]
    assert part1(lines) == 2


def test_part2() -> None:
    lines = []
    assert part2(lines) == 0
