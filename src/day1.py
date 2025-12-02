def part1(lines: list[str]) -> int:
    total = 0
    lock = 50
    for line in lines:
        direction = 1 if line[0] == "R" else -1
        number = int(line[1:])

        total += lock == 0

        lock = (lock + direction * number) % 100
    return total


def part2(lines: list[str]) -> int:
    total = 0
    lock = 50
    for line in lines:
        direction = 1 if line[0] == "R" else -1
        number = int(line[1:])

        if direction == -1 and number >= lock:
            total += (number - lock) // 100 + (lock != 0)
        if direction == 1 and number >= 100 - lock:
            total += (number + lock - 100) // 100 + 1

        lock = (lock + direction * number) % 100
    return total


def test_part1() -> None:
    lines = ["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]
    assert part1(lines) == 3


def test_part2() -> None:
    lines = ["L68", "L30", "R48", "L5", "R60", "L55", "L1", "L99", "R14", "L82"]
    assert part2(lines) == 6
