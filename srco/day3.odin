package main

import "core:fmt"
import "core:os"
import "core:strconv"
import "core:strings"
import "core:time"

part1 :: proc(lines: []string) -> i64 {
	total := 0

	for line in lines {
		line := strings.trim_space(line)
		digits: [2]u8
		start := 0

		for i in 0 ..< 2 {
			max_digit: u8 = '0'
			best_idx := -1

			for j in start ..= (len(line) - 2 + i) {
				if line[j] > max_digit {
					max_digit = line[j]
					best_idx = j
				}
			}

			digits[i] = max_digit
			start = best_idx + 1
		}

		digit_str := string(digits[:])
		num, _ := strconv.parse_int(digit_str)
		total += num
	}

	return i64(total)
}

part2 :: proc(lines: []string) -> i64 {
	total: i64 = 0

	for line in lines {
		line := strings.trim_space(line)
		digits: [12]u8
		start := 0

		for i in 0 ..< 12 {
			max_digit: u8 = '0'
			best_idx := -1

			for j in start ..= (len(line) - 12 + i) {
				if line[j] > max_digit {
					max_digit = line[j]
					best_idx = j
				}
			}

			digits[i] = max_digit
			start = best_idx + 1
		}

		digit_str := string(digits[:])
		num, _ := strconv.parse_i64(digit_str)
		total += num
	}

	return total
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
	data, ok := os.read_entire_file("inputs/day3.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 17535
	result := part1(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}

@(test)
test_part2 :: proc(t: ^testing.T) {
	data, ok := os.read_entire_file("inputs/day3.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 173577199527257
	result := part2(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}
