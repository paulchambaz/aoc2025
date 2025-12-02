import argparse
import importlib
import inspect
import os
import statistics
from collections.abc import Callable
from contextlib import redirect_stdout
from pathlib import Path
from timeit import repeat


def get_stats(times: list[float]) -> tuple[float, float, float]:
    iqr = sorted(times)[len(times) // 4 : 3 * len(times) // 4]
    iqm = statistics.mean(iqr)
    return iqr[0], iqm, iqr[-1]


def get_loc(func: Callable) -> int:
    source = inspect.getsource(func)
    lines = source.strip().split("\n")
    return len([line for line in lines if line.strip()])


def main() -> None:
    parser = argparse.ArgumentParser(description="Run AOC day")
    parser.add_argument("day", type=int, help="Day number to run")
    args = parser.parse_args()

    input_file = Path(f"inputs/day{args.day}.txt")
    with open(input_file) as f:
        lines = [line.rstrip("\n") for line in f]

    module = importlib.import_module(f"day{args.day}")

    print(module.part1(lines))
    print(module.part2(lines))

    with open(os.devnull, "w") as devnull, redirect_stdout(devnull):
        part1_times = repeat(lambda: module.part1(lines), repeat=15, number=1)
        part2_times = repeat(lambda: module.part2(lines), repeat=15, number=1)

    p1_stats = get_stats(part1_times)
    p2_stats = get_stats(part2_times)

    p1_loc = get_loc(module.part1)
    p2_loc = get_loc(module.part2)

    print(
        f"{p1_loc}loc {p1_stats[0] * 1000:.3f}ms {p1_stats[1] * 1000:.3f}ms {p1_stats[2] * 1000:.3f}ms"
    )
    print(
        f"{p2_loc}loc {p2_stats[0] * 1000:.3f}ms {p2_stats[1] * 1000:.3f}ms {p2_stats[2] * 1000:.3f}ms"
    )


if __name__ == "__main__":
    main()
