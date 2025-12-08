def part1(lines: list[str]) -> int:
    beams = [False for i in range(len(lines[0]))]
    beams[lines[0].find("S")] = True
    total = 0
    for line in lines:
        for i, c in enumerate(line):
            if c == "^" and beams[i]:
                total += 1
                beams[i - 1] = True
                beams[i + 1] = True
                beams[i] = False

    return total


def part2(lines: list[str]) -> int:
    beams = [0 for i in range(len(lines[0]))]
    beams[lines[0].find("S")] = 1

    for line in lines:
        for i, c in enumerate(line):
            if c == "^" and beams[i]:
                beams[i - 1] += beams[i]
                beams[i + 1] += beams[i]
                beams[i] = 0

    return sum(beams)


def test_part1() -> None:
    lines = [
        ".......S.......",
        "...............",
        ".......^.......",
        "...............",
        "......^.^......",
        "...............",
        ".....^.^.^.....",
        "...............",
        "....^.^...^....",
        "...............",
        "...^.^...^.^...",
        "...............",
        "..^...^.....^..",
        "...............",
        ".^.^.^.^.^...^.",
        "...............",
    ]
    assert part1(lines) == 21


def test_part2() -> None:
    lines = [
        ".......S.......",
        "...............",
        ".......^.......",
        "...............",
        "......^.^......",
        "...............",
        ".....^.^.^.....",
        "...............",
        "....^.^...^....",
        "...............",
        "...^.^...^.^...",
        "...............",
        "..^...^.....^..",
        "...............",
        ".^.^.^.^.^...^.",
        "...............",
    ]
    assert part2(lines) == 40
