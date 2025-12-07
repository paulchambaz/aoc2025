package main

import "core:fmt"
import "core:os"
import "core:strings"
import "core:time"

part1 :: proc(lines: []string) -> i64 {
	beams := make(map[int]bool)
	defer delete(beams)
	beams[strings.index_byte(lines[0], 'S')] = true

	splitters := make([dynamic][]int)
	defer {
		for slice in splitters {
			delete(slice)
		}
		delete(splitters)
	}

	for i in 1 ..< len(lines) {
		line := lines[i]
		if strings.contains(line, "^") {
			positions := make([dynamic]int)
			for c, j in line {
				if c == '^' {
					append(&positions, j)
				}
			}

			positions_slice := make([]int, len(positions))
			copy(positions_slice, positions[:])
			append(&splitters, positions_slice)
			delete(positions)
		}
	}

	total: i64 = 0
	for splits in splitters {
		next_beams := make(map[int]bool)

		for beam in beams {
			found := false
			for split in splits {
				if beam == split {
					found = true
					break
				}
			}

			if found {
				total += 1
				next_beams[beam - 1] = true
				next_beams[beam + 1] = true
			} else {
				next_beams[beam] = true
			}
		}

		delete(beams)
		beams = next_beams
	}

	return total
}

part2 :: proc(lines: []string) -> i64 {
	beams := make(map[int]int)
	defer delete(beams)
	beams[strings.index_byte(lines[0], 'S')] = 1

	splitters := make([dynamic][]int)
	defer {
		for slice in splitters {
			delete(slice)
		}
		delete(splitters)
	}

	for i in 1 ..< len(lines) {
		line := lines[i]
		if strings.contains(line, "^") {
			positions := make([dynamic]int)
			for c, j in line {
				if c == '^' {
					append(&positions, j)
				}
			}

			positions_slice := make([]int, len(positions))
			copy(positions_slice, positions[:])
			append(&splitters, positions_slice)
			delete(positions)
		}
	}

	for splits in splitters {
		next_beams := make(map[int]int)

		for beam, count in beams {
			found := false
			for split in splits {
				if beam == split {
					found = true
					break
				}
			}

			if found {
				next_beams[beam - 1] = next_beams[beam - 1] + count
				next_beams[beam + 1] = next_beams[beam + 1] + count
			} else {
				next_beams[beam] = next_beams[beam] + count
			}
		}

		delete(beams)
		beams = next_beams
	}

	total := 0
	for _, count in beams {
		total += count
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

	RUNS :: 10000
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
	data, ok := os.read_entire_file("inputs/day7.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 1660
	result := part1(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}

@(test)
test_part2 :: proc(t: ^testing.T) {
	data, ok := os.read_entire_file("inputs/day7.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 305999729392659
	result := part2(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}
