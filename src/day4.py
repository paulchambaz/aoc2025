import numpy as np
from scipy.ndimage import convolve


def count_neighbors(array: np.ndarray, w: int, h: int) -> np.ndarray:
    array2d = array.reshape((w, h))
    kernel = np.array([[1, 1, 1], [1, 0, 1], [1, 1, 1]])
    neighbors = convolve(array2d, kernel, mode="constant").flatten()
    return neighbors * array


def part1(lines: list[str]) -> int:
    w, h = len(lines[0]), len(lines)
    array = np.array([1 if c == "@" else 0 for line in lines for c in line])
    neighbors = count_neighbors(array, w, h)
    return np.sum(array[neighbors < 4])


def part2(lines: list[str]) -> int:
    w, h = len(lines[0]), len(lines)
    array = np.array([1 if c == "@" else 0 for line in lines for c in line])
    neighbors = count_neighbors(array, w, h)

    offsets = np.array([-(w + 1), -w, -(w - 1), -1, 1, w - 1, w, w + 1])
    accessibles = np.where(array & (neighbors < 4))[0]

    total = 0
    while len(accessibles) > 0:
        total += len(accessibles)

        update = (accessibles[:, None] + offsets).flatten()
        update = update[(update >= 0) & (update < w * h)]

        mask = neighbors[update] > 3
        np.add.at(neighbors, update, -1)
        mask = mask & (neighbors[update] <= 3)

        accessibles = np.unique(update[mask])

    return total


def test_part1() -> None:
    lines = [
        "..@@.@@@@.",
        "@@@.@.@.@@",
        "@@@@@.@.@@",
        "@.@@@@..@.",
        "@@.@@@@.@@",
        ".@@@@@@@.@",
        ".@.@.@.@@@",
        "@.@@@.@@@@",
        ".@@@@@@@@.",
        "@.@.@@@.@.",
    ]
    assert part1(lines) == 13


def test_part2() -> None:
    lines = [
        "..@@.@@@@.",
        "@@@.@.@.@@",
        "@@@@@.@.@@",
        "@.@@@@..@.",
        "@@.@@@@.@@",
        ".@@@@@@@.@",
        ".@.@.@.@@@",
        "@.@@@.@@@@",
        ".@@@@@@@@.",
        "@.@.@@@.@.",
    ]
    assert part2(lines) == 43
