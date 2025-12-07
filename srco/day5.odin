package main

import "core:fmt"
import "core:os"
import "core:slice"
import "core:strconv"
import "core:strings"
import "core:time"

part1 :: proc(lines: []string) -> i64 {
	ranges := make([dynamic][2]int)
	defer delete(ranges)

	ingredients := make([dynamic]int)
	defer delete(ingredients)

	parsing_ingredients := false
	for line in lines {
		if line == "" {
			parsing_ingredients = true
			continue
		}

		if !parsing_ingredients {
			parts := strings.split(line, "-")
			defer delete(parts)
			start, _ := strconv.parse_int(parts[0])
			end, _ := strconv.parse_int(parts[1])
			append(&ranges, [2]int{start, end})
		} else {
			ingredient, _ := strconv.parse_int(line)
			append(&ingredients, ingredient)
		}
	}

	slice.sort_by(ranges[:], proc(a, b: [2]int) -> bool {
		return a[0] < b[0]
	})
	mranges := make([dynamic][2]int)
	defer delete(mranges)
	for range in ranges {
		if len(mranges) > 0 && mranges[len(mranges) - 1][1] >= range[0] {
			mranges[len(mranges) - 1][1] = max(mranges[len(mranges) - 1][1], range[1])
		} else {
			append(&mranges, range)
		}
	}

	slice.sort(ingredients[:])
	count := 0
	current_id := 0
	for ingredient in ingredients {
		for {
			if current_id >= len(mranges) {
				return i64(count)
			}
			if ingredient <= mranges[current_id][1] {
				break
			}
			current_id += 1
		}
		if mranges[current_id][0] <= ingredient {
			count += 1
		}
	}

	return i64(count)
}

part2 :: proc(lines: []string) -> i64 {
	ranges := make([dynamic][2]int)
	defer delete(ranges)

	for line in lines {
		if line == "" {
			break
		}

		parts := strings.split(line, "-")
		defer delete(parts)
		start, _ := strconv.parse_int(parts[0])
		end, _ := strconv.parse_int(parts[1])
		append(&ranges, [2]int{start, end})
	}

	slice.sort_by(ranges[:], proc(a, b: [2]int) -> bool {
		return a[0] < b[0]
	})

	if len(ranges) == 0 do return 0

	i := 0
	start := ranges[i][0]
	max_end := ranges[i][1]
	total := 0

	for {
		if i + 1 == len(ranges) {
			total += max_end - start + 1
			break
		}
		if max_end <= ranges[i + 1][0] {
			total += max_end - start + 1
			start = ranges[i + 1][0]
			max_end = ranges[i + 1][1]
		} else {
			max_end = max(max_end, ranges[i + 1][1])
		}
		i += 1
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
	data, ok := os.read_entire_file("inputs/day5.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 635
	result := part1(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}

@(test)
test_part2 :: proc(t: ^testing.T) {
	data, ok := os.read_entire_file("inputs/day5.txt")
	if !ok do panic("Could not read input file")
	defer delete(data)

	content := string(data)
	lines := strings.split_lines(strings.trim_space(content))
	defer delete(lines)

	expected: i64 = 369761800782636
	result := part2(lines)
	testing.expect(t, result == expected, fmt.tprintf("Expected %d, got %d", expected, result))
}
