def part1(lines: list[str]) -> int:
    beams = {lines[0].find("S")}
    splitters = [
        [i for i, c in enumerate(line) if c == "^"]
        for line in lines[1:]
        if "^" in line
    ]

    total = 0
    for splits in splitters:
        next_beams = set()
        for beam in beams:
            if beam in splits:
                total += 1
                next_beams.add(beam - 1)
                next_beams.add(beam + 1)
            else:
                next_beams.add(beam)
        beams = next_beams

    return total


def part2(lines: list[str]) -> int:
    beams = {lines[0].find("S"): 1}
    splitters = [
        [i for i, char in enumerate(line) if char == "^"]
        for line in lines[1:]
        if "^" in line
    ]

    for splits in splitters:
        next_beams = {}
        for beam, count in beams.items():
            if beam in splits:
                next_beams[beam - 1] = next_beams.get(beam - 1, 0) + count
                next_beams[beam + 1] = next_beams.get(beam + 1, 0) + count
            else:
                next_beams[beam] = next_beams.get(beam, 0) + count
        beams = next_beams

    return sum(beams.values())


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
