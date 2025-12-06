import math
from itertools import groupby, zip_longest
from operator import add, mul


def part1(lines: list[str]) -> int:
    ops = list(map({"+": (0, add), "*": (1, mul)}.get, lines[-1].split()))
    totals = [i for (i, _) in ops]

    for line in lines[:-1]:
        numbers = list(map(int, line.split()))
        totals = [
            op(t, n) for (_, op), t, n in zip(ops, totals, numbers, strict=True)
        ]

    return sum(totals)


def part2(lines: list[str]) -> int:
    ops = list(map({"+": sum, "*": math.prod}.get, lines[-1].split()))

    groups = [
        [int(x) for x in group]
        for is_empty, group in groupby(
            list(map("".join, zip_longest(*lines[:-1], fillvalue=" "))),
            key=lambda x: x.isspace(),
        )
        if not is_empty
    ]

    results = [op(group) for op, group in zip(ops, groups, strict=True)]
    return sum(results)


def test_part1() -> None:
    lines = [
        "123 328  51 64",
        " 45 64  387 23",
        "  6 98  215 314",
        "*   +   *   +",
    ]
    assert part1(lines) == 4277556


def test_part2() -> None:
    lines = [
        "123 328  51 64",
        " 45 64  387 23",
        "  6 98  215 314",
        "*   +   *   +",
    ]
    assert part2(lines) == 3263827
