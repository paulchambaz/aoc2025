package main

import "core:fmt"
import "core:os"
import "core:strings"
import "core:time"


count_neighbors :: proc(lines: []string) -> [][]int {
	rows := len(lines)
	cols := len(lines[0])
	result := make([][]int, rows + 2)
	for i in 0 ..< rows + 2 {
		result[i] = make([]int, cols + 2)
	}
	for i in 0 ..< rows {
		for j in 0 ..< cols {
			if lines[i][j] != '@' do continue

			count := 0
			for di in -1 ..= 1 {
				for dj in -1 ..= 1 {
					if di == 0 && dj == 0 do continue

					ni, nj := i + di, j + dj
					if ni >= 0 && ni < rows && nj >= 0 && nj < cols && lines[ni][nj] == '@' {
						count += 1
					}
				}
			}
			result[i + 1][j + 1] = count
		}
	}
	return result
}

part1 :: proc(lines: []string) -> i64 {
	neighbors := count_neighbors(lines)
	defer {
		for row in neighbors {
			delete(row)
		}
		delete(neighbors)
	}

	rows := len(lines)
	cols := len(lines[0])
	total := 0
	for i in 0 ..< rows {
		for j in 0 ..< cols {
			if lines[i][j] == '@' && neighbors[i + 1][j + 1] < 4 {
				total += 1
			}
		}
	}
	return i64(total)
}

part2 :: proc(lines: []string) -> i64 {
	neighbors := count_neighbors(lines)
	defer {
		for row in neighbors {
			delete(row)
		}
		delete(neighbors)
	}

	rows := len(lines)
	cols := len(lines[0])

	orows := []int{-1, -1, -1, 0, 0, 1, 1, 1}
	ocols := []int{-1, 0, 1, -1, 1, -1, 0, 1}

	accessibles := make([dynamic][2]int)
	defer delete(accessibles)

	for i in 0 ..< rows {
		for j in 0 ..< cols {
			if lines[i][j] == '@' && neighbors[i + 1][j + 1] < 4 {
				append(&accessibles, [2]int{i, j})
			}
		}
	}

	total := 0
	for len(accessibles) > 0 {
		pos := pop(&accessibles)
		i, j := pos[0], pos[1]
		total += 1

		for k in 0 ..< len(orows) {
			ni := i + orows[k]
			nj := j + ocols[k]

			neighbors[ni + 1][nj + 1] -= 1
			if neighbors[ni + 1][nj + 1] == 3 {
				append(&accessibles, [2]int{ni, nj})
			}
		}
	}

	return i64(total)
}


main :: proc() {
	data, ok := os.read_entire_file_from_handle(os.stdin)
	if !ok do return
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	fmt.println(part1(lines))
	fmt.println(part2(lines))

	RUNS :: 1000
	total_time1, total_time2: time.Duration

	for i in 0 ..< RUNS {
		start := time.now()
		part1(lines)
		total_time1 += time.since(start)

		start = time.now()
		part2(lines)
		total_time2 += time.since(start)
	}

	fmt.printf("Part1: %.3f μs\n", time.duration_microseconds(total_time1) / RUNS)
	fmt.printf("Part2: %.3f μs\n", time.duration_microseconds(total_time2) / RUNS)
}

import "core:testing"

@(test)
test_part1 :: proc(t: ^testing.T) {
	data, ok := os.read_entire_file("inputs/day4.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 1356
	result := part1(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}

@(test)
test_part2 :: proc(t: ^testing.T) {
	data, ok := os.read_entire_file("inputs/day4.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 8713
	result := part2(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}
