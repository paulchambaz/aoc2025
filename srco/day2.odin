package main

import "core:fmt"
import "core:math"
import "core:os"
import "core:strconv"
import "core:strings"
import "core:time"

pow10 :: proc(exponent: int) -> i64 {
	return i64(math.pow10_f64(f64(exponent)))
}

part1 :: proc(lines: []string) -> i64 {
	numbers := make(map[i64]bool)
	defer delete(numbers)

	range_parts := strings.split(lines[0], ",")
	defer delete(range_parts)

	for part in range_parts {
		dash_parts := strings.split(strings.trim_space(part), "-")
		defer delete(dash_parts)

		start, _ := strconv.parse_i64(dash_parts[0])
		end, _ := strconv.parse_i64(dash_parts[1])

		min_len := math.count_digits_of_base(start, 10)
		max_len := math.count_digits_of_base(end, 10)

		for length in min_len ..= max_len {
			if length % 2 != 0 do continue

			part := length / 2
			mult := pow10(part) + 1
			min_pattern := max(pow10(part - 1), (start + mult - 1) / mult)
			max_pattern := min(pow10(part) - 1, end / mult)

			for pattern in min_pattern ..= max_pattern {
				numbers[pattern * mult] = true
			}
		}
	}

	total: i64 = 0
	for num in numbers {
		total += num
	}
	return total
}

part2 :: proc(lines: []string) -> i64 {
	numbers := make(map[i64]bool)
	defer delete(numbers)

	range_parts := strings.split(lines[0], ",")
	defer delete(range_parts)

	for part in range_parts {
		dash_parts := strings.split(strings.trim_space(part), "-")
		defer delete(dash_parts)

		start, _ := strconv.parse_i64(dash_parts[0])
		end, _ := strconv.parse_i64(dash_parts[1])

		min_len := math.count_digits_of_base(start, 10)
		max_len := math.count_digits_of_base(end, 10)

		for length in min_len ..= max_len {
			for k in 2 ..= length {
				if length % k != 0 do continue

				part := length / k
				base := pow10(part)
				mult := (pow10(part * k) - 1) / (base - 1)

				min_pattern := max(pow10(part - 1), (start + mult - 1) / mult)
				max_pattern := min(pow10(part) - 1, end / mult)

				for pattern in min_pattern ..= max_pattern {
					numbers[pattern * mult] = true
				}
			}
		}
	}

	total: i64 = 0
	for num in numbers {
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
	data, ok := os.read_entire_file("inputs/day2.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 23560874270
	result := part1(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}

@(test)
test_part2 :: proc(t: ^testing.T) {
	data, ok := os.read_entire_file("inputs/day2.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 44143124633
	result := part2(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}
