def part1(lines: list[str]) -> int:
    total = 0
    for line in lines:
        digits, start = "", 0

        for i in range(2):
            max_digit, best_idx = "0", -1

            for j in range(start, len(line) - 1 + i):
                if line[j] > max_digit:
                    max_digit, best_idx = line[j], j

            digits += max_digit
            start = best_idx + 1

        total += int(digits)

    return total


def part2(lines: list[str]) -> int:
    total = 0
    for line in lines:
        digits, start = "", 0

        for i in range(12):
            max_digit, best_idx = "0", -1

            for j in range(start, len(line) - 11 + i):
                if line[j] > max_digit:
                    max_digit, best_idx = line[j], j

            digits += max_digit
            start = best_idx + 1

        total += int(digits)

    return total


def test_part1() -> None:
    lines = [
        "987654321111111",
        "811111111111119",
        "234234234234278",
        "818181911112111",
    ]
    assert part1(lines) == 357


def test_part2() -> None:
    lines = [
        "987654321111111",
        "811111111111119",
        "234234234234278",
        "818181911112111",
    ]
    assert part2(lines) == 3121910778619
