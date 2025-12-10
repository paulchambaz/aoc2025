from collections import deque

import pulp


def part1(lines: list[str]) -> int:
    lines = [line.split() for line in lines]
    indicators = [parts[0][1:-1] for parts in lines]
    button_wirings = [
        [[int(x) for x in part[1:-1].split(",") if x] for part in parts[1:-1]]
        for parts in lines
    ]

    def solve_machine(target: str, buttons: list[list[int]]) -> int:
        n = len(target)
        initial_state = "." * n

        visited = {initial_state: 0}
        queue = deque([initial_state])

        while True:
            current_state = queue.popleft()
            current_presses = visited[current_state]

            for button in buttons:
                new_state = list(current_state)
                for i in button:
                    new_state[i] = "#" if new_state[i] == "." else "."

                new_state = "".join(new_state)
                new_presses = current_presses + 1

                if new_state == target:
                    return new_presses

                if new_state not in visited or visited[new_state] > new_presses:
                    visited[new_state] = new_presses
                    queue.append(new_state)

    return sum(
        solve_machine(target, buttons)
        for target, buttons in zip(indicators, button_wirings, strict=True)
    )


def part2(lines: list[str]) -> int:
    lines = [line.split() for line in lines]
    button_wirings = [
        [[int(x) for x in part[1:-1].split(",") if x] for part in parts[1:-1]]
        for parts in lines
    ]
    joltages = [[int(x) for x in parts[-1][1:-1].split(",")] for parts in lines]

    up_bound = [
        [
            max((targets[i] for i in buttons if i < len(targets)), default=0)
            for buttons in button_wirings[k]
        ]
        for k, targets in enumerate(joltages)
    ]

    prob = pulp.LpProblem("Part2", pulp.LpMinimize)

    x = [
        [
            pulp.LpVariable(
                f"x_{k}_{j}", lowBound=0, upBound=up_bound[k][j], cat="Integer"
            )
            for j in range(len(button_wirings[k]))
        ]
        for k in range(len(joltages))
    ]

    prob += pulp.lpSum([var for machine in x for var in machine])

    for k, (targets, buttons_list) in enumerate(
        zip(joltages, button_wirings, strict=True)
    ):
        for i, target in enumerate(targets):
            prob += (
                pulp.lpSum(
                    x[k][j]
                    for j, buttons in enumerate(buttons_list)
                    if i in buttons
                )
                == target
            )

    prob.solve(pulp.GLPK_CMD(msg=0))
    return int(pulp.value(prob.objective))


def test_part1() -> None:
    lines = [
        "[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}",
        "[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}",
        "[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}",
    ]
    assert part1(lines) == 7


def test_part2() -> None:
    lines = [
        "[.##.] (3) (1,3) (2) (2,3) (0,2) (0,1) {3,5,4,7}",
        "[...#.] (0,2,3,4) (2,3) (0,4) (0,1,2) (1,2,3,4) {7,5,12,7,2}",
        "[.###.#] (0,1,2,3,4) (0,3,4) (0,1,2,4,5) (1,2) {10,11,11,5,10,5}",
    ]
    assert part2(lines) == 33
