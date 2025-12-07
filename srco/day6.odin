package main

import "core:fmt"
import "core:os"
import "core:strconv"
import "core:strings"
import "core:time"

part1 :: proc(lines: []string) -> i64 {
	ops_line := lines[len(lines) - 1]
	ops_tokens := strings.fields(ops_line)
	defer delete(ops_tokens)

	ops := make([]rune, len(ops_tokens))
	defer delete(ops)

	totals := make([]i64, len(ops_tokens))
	defer delete(totals)

	for op_str, i in ops_tokens {
		op_rune := rune(op_str[0])
		ops[i] = op_rune

		if op_rune == '+' {
			totals[i] = 0
		} else if op_rune == '*' {
			totals[i] = 1
		}
	}

	for line in lines[:len(lines) - 1] {
		numbers_str := strings.fields(line)
		defer delete(numbers_str)

		for num_str, i in numbers_str {
			num, ok := strconv.parse_int(num_str)
			if !ok do continue

			if ops[i] == '+' {
				totals[i] += i64(num)
			} else if ops[i] == '*' {
				totals[i] *= i64(num)
			}
		}
	}

	result: i64 = 0
	for total in totals {
		result += total
	}

	return result
}

part2 :: proc(lines: []string) -> i64 {
	ops_line := lines[len(lines) - 1]
	ops_tokens := strings.fields(ops_line)
	defer delete(ops_tokens)

	ops := make([]rune, len(ops_tokens))
	defer delete(ops)

	for op_str, i in ops_tokens {
		ops[i] = rune(op_str[0])
	}

	data_lines := lines[:len(lines) - 1]
	max_width := 0
	for line in data_lines {
		if len(line) > max_width {
			max_width = len(line)
		}
	}

	transposed := make([]string, max_width)
	defer {
		for str in transposed {
			delete(str)
		}
		delete(transposed)
	}

	for col in 0 ..< max_width {
		column_builder := strings.builder_make()
		defer strings.builder_destroy(&column_builder)

		for line in data_lines {
			if col < len(line) {
				strings.write_byte(&column_builder, line[col])
			} else {
				strings.write_byte(&column_builder, ' ')
			}
		}
		transposed[col] = strings.clone(strings.to_string(column_builder))
	}

	groups := make([dynamic][dynamic]i64)
	defer {
		for group in groups {
			delete(group)
		}
		delete(groups)
	}

	current_group: [dynamic]i64 = make([dynamic]i64)
	for column in transposed {
		is_whitespace := len(strings.trim_space(column)) == 0
		if is_whitespace {
			append(&groups, current_group)
			current_group = make([dynamic]i64)
		} else {
			if num, ok := strconv.parse_i64(strings.trim_space(column)); ok {
				append(&current_group, num)
			}
		}
	}
	append(&groups, current_group)

	results := make([]i64, len(groups))
	defer delete(results)

	for group, i in groups {
		if ops[i] == '+' {
			results[i] = 0
			for num in group {
				results[i] += num
			}
		} else if ops[i] == '*' {
			results[i] = 1
			for num in group {
				results[i] *= num
			}
		}
	}

	result: i64 = 0
	for res in results {
		result += res
	}

	return result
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
	data, ok := os.read_entire_file("inputs/day6.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 4449991244405
	result := part1(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}

@(test)
test_part2 :: proc(t: ^testing.T) {
	data, ok := os.read_entire_file("inputs/day6.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 9348430857627
	result := part2(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}
