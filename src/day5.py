def part1(lines: list[str]) -> int:
    split_id = lines.index("")
    ranges = [tuple(map(int, line.split("-"))) for line in lines[:split_id]]
    ingredients = [int(line) for line in lines[split_id + 1 :]]

    ranges.sort(key=lambda x: x[0])
    mranges = []
    for start, end in ranges:
        if mranges and mranges[-1][1] >= start:
            mranges[-1][1] = max(mranges[-1][1], end)
        else:
            mranges.append([start, end])

    ingredients.sort()
    count = 0
    current_id = 0
    for ingredient in ingredients:
        while True:
            if current_id >= len(mranges):
                return count

            if ingredient <= mranges[current_id][1]:
                break

            current_id += 1

        if mranges[current_id][0] <= ingredient:
            count += 1

    return count


def part2(lines: list[str]) -> int:
    split_id = lines.index("")
    ranges = [tuple(map(int, line.split("-"))) for line in lines[:split_id]]

    ranges.sort(key=lambda x: x[0])
    i = 0
    start = ranges[i][0]
    max_end = ranges[i][1]
    total = 0

    while True:
        if i + 1 == len(ranges):
            total += max_end - start + 1
            break
        if max_end <= ranges[i + 1][0]:
            total += max_end - start + 1
            start = ranges[i + 1][0]
            max_end = ranges[i + 1][1]
        else:
            max_end = max(max_end, ranges[i + 1][1])
        i += 1
    return total


def test_part1() -> None:
    lines = [
        "3-5",
        "10-14",
        "16-20",
        "12-18",
        "",
        "1",
        "5",
        "8",
        "11",
        "17",
        "32",
    ]
    assert part1(lines) == 3


def test_part2() -> None:
    lines = [
        "3-5",
        "10-14",
        "16-20",
        "12-18",
        "",
        "1",
        "5",
        "8",
        "11",
        "17",
        "32",
    ]
    assert part2(lines) == 14
