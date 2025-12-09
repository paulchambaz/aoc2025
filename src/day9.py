from itertools import pairwise

import numpy as np
from scipy import ndimage


def part1(lines: list[str]) -> int:
    points = np.array([list(map(int, line.split(","))) for line in lines])
    n = len(points)

    rows, cols = np.triu_indices(n, k=n / 4)
    widths = np.abs(points[rows, 0] - points[cols, 0]) + 1
    heights = np.abs(points[rows, 1] - points[cols, 1]) + 1
    areas = widths * heights

    return np.max(areas)


def part2(lines: list[str]) -> int:
    points = np.array([list(map(int, line.split(","))) for line in lines])
    n = len(points)

    rows, cols = np.triu_indices(n, k=n / 16)

    all_x = np.unique(points[:, 0])
    all_y = np.unique(points[:, 1])
    cx = {x: i for i, x in enumerate(all_x)}
    cy = {y: i for i, y in enumerate(all_y)}
    cpoints = np.array([(cx[x], cy[y]) for x, y in points])

    grid = np.zeros((len(all_y), len(all_x)), dtype=int)
    grid[cpoints[:, 1], cpoints[:, 0]] = 1

    for (x1, y1), (x2, y2) in pairwise([*cpoints, cpoints[0]]):
        if x1 == x2:
            y_start, y_end = min(y1, y2), max(y1, y2)
            grid[y_start : y_end + 1, x1] = 1
        else:
            x_start, x_end = min(x1, x2), max(x1, x2)
            grid[y1, x_start : x_end + 1] = 1

    grid = ndimage.binary_fill_holes(grid)

    min_x = np.minimum(cpoints[rows, 0], cpoints[cols, 0])
    max_x = np.maximum(cpoints[rows, 0], cpoints[cols, 0])
    min_y = np.minimum(cpoints[rows, 1], cpoints[cols, 1])
    max_y = np.maximum(cpoints[rows, 1], cpoints[cols, 1])
    total_tiles = (max_x - min_x + 1) * (max_y - min_y + 1)

    integral = np.cumsum(np.cumsum(np.pad(grid, 1), axis=1), axis=0)
    valid_tiles = (
        integral[max_y + 1, max_x + 1]
        - integral[min_y, max_x + 1]
        - integral[max_y + 1, min_x]
        + integral[min_y, min_x]
    )

    valid = valid_tiles == total_tiles
    valid_rows = rows[valid]
    valid_cols = cols[valid]

    widths = np.abs(points[valid_rows, 0] - points[valid_cols, 0]) + 1
    heights = np.abs(points[valid_rows, 1] - points[valid_cols, 1]) + 1
    areas = widths * heights

    return np.max(areas)


def test_part1() -> None:
    lines = [
        "7,1",
        "11,1",
        "11,7",
        "9,7",
        "9,5",
        "2,5",
        "2,3",
        "7,3",
    ]
    assert part1(lines) == 50


def test_part2() -> None:
    lines = [
        "7,1",
        "11,1",
        "11,7",
        "9,7",
        "9,5",
        "2,5",
        "2,3",
        "7,3",
    ]
    assert part2(lines) == 24
    assert part2(lines) == 24
