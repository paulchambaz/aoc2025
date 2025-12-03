import math


def part1(lines: list[str]) -> int:
    ranges = [
        tuple(map(int, element.strip().split("-")))
        for element in lines[0].split(",")
    ]

    totals = set()
    for start, end in ranges:
        min_len, max_len = len(str(start)), len(str(end))

        for length in range(min_len, max_len + 1):
            if length % 2 != 0:
                continue

            part = length // 2
            mult = 10**part + 1

            min_pattern = max(10 ** (part - 1), math.ceil(start / mult))
            max_pattern = min(10**part - 1, math.floor(end / mult))

            for pattern in range(min_pattern, max_pattern + 1):
                totals.add(pattern * mult)

    return sum(totals)


def part2(lines: list[str]) -> int:
    ranges = [
        tuple(map(int, element.strip().split("-")))
        for element in lines[0].split(",")
    ]

    totals = set()
    for start, end in ranges:
        min_len, max_len = len(str(start)), len(str(end))

        for length in range(min_len, max_len + 1):
            for k in range(2, length + 1):
                if length % k != 0:
                    continue

                part = length // k
                mult = (10 ** (part * k) - 1) // (10**part - 1)

                min_pattern = max(10 ** (part - 1), math.ceil(start / mult))
                max_pattern = min(10**part - 1, math.floor(end / mult))

                for pattern in range(min_pattern, max_pattern + 1):
                    totals.add(pattern * mult)

    return sum(totals)


def test_part1() -> None:
    lines = [
        "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
    ]
    assert part1(lines) == 1227775554


def test_part2() -> None:
    lines = [
        "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"
    ]
    assert part2(lines) == 4174379265
