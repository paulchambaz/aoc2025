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
    days = sorted(
        [
            int(f.stem.replace("day", ""))
            for f in Path(".").glob("inputs/day*.txt")
        ]
    )

    modules = []
    inputs = []
    total_loc = 0
    for day in days:
        input_file = Path(f"inputs/day{day}.txt")
        with open(input_file) as f:
            lines = [line.rstrip("\n") for line in f]
        module = importlib.import_module(f"day{day}")
        modules.append(module)
        inputs.append(lines)
        total_loc += get_loc(module.part1) + get_loc(module.part2)

    with open(os.devnull, "w") as devnull, redirect_stdout(devnull):
        times = repeat(
            lambda: [
                m.part1(i) + m.part2(i)
                for m, i in zip(modules, inputs, strict=True)
            ],
            repeat=1500,
            number=1,
        )

    stats = get_stats(times)
    print(
        f"All days : {total_loc}loc {stats[0] * 1000:.3f}ms {stats[1] * 1000:.3f}ms {stats[2] * 1000:.3f}ms"
    )


if __name__ == "__main__":
    main()
