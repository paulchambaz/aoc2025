package main

import "core:fmt"
import "core:os"
import "core:strconv"
import "core:strings"
import "core:time"

part1 :: proc(lines: []string) -> i64 {
	total, lock := 0, 50

	for line in lines {
		direction := line[0] == 'R' ? 1 : -1
		number, _ := strconv.parse_int(line[1:])

		total += lock == 0 ? 1 : 0
		lock = (lock + direction * number) % 100
		if lock < 0 do lock += 100
	}
	return i64(total)
}

part2 :: proc(lines: []string) -> i64 {
	total, lock := 0, 50

	for line in lines {
		direction := line[0] == 'R' ? 1 : -1
		number, _ := strconv.parse_int(line[1:])

		if direction == -1 && number >= lock {
			total += (number - lock) / 100 + (lock != 0 ? 1 : 0)
		}
		if direction == 1 && number >= 100 - lock {
			total += (number + lock - 100) / 100 + 1
		}

		lock = (lock + direction * number) % 100
		if lock < 0 do lock += 100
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
	data, ok := os.read_entire_file("inputs/day1.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 969
	result := part1(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}

@(test)
test_part2 :: proc(t: ^testing.T) {
	data, ok := os.read_entire_file("inputs/day1.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 5887
	result := part2(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}
