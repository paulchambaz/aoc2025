package main

import "core:fmt"
import "core:os"
import "core:strings"
import "core:time"

part1 :: proc(lines: []string) -> i64 {
  beams := make([]bool, len(lines[0]))
	defer delete(beams)
	beams[strings.index_byte(lines[0], 'S')] = true

	total: i64 = 0
	for line in lines {
		for c, i in line {
			if c == '^' && beams[i] {
				total += 1
				beams[i - 1] = true
				beams[i + 1] = true
				beams[i] = false
			}
		}
	}
	return total
}

part2 :: proc(lines: []string) -> i64 {
  beams := make([]int, len(lines[0]))
	defer delete(beams)
	beams[strings.index_byte(lines[0], 'S')] = 1

	for line in lines {
		for c, i in line {
			if c == '^' && beams[i] > 0 {
				beams[i - 1] += beams[i]
				beams[i + 1] += beams[i]
				beams[i] = 0
			}
		}
	}

	total := 0
	for count in beams {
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
