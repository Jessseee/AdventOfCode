# Day 13 of Advent of Code 2020
# Shuttle bus schedules
import unittest

from aoc.helpers import import_input, parse_input


def catch_first_bus(cur_time, schedule, earliest_timestamp):
    for col in schedule:
        if col != "x":
            if cur_time % col == 0:
                print(f"timestamp: {cur_time}, bus: {col}")
                return (cur_time - earliest_timestamp) * col
    return catch_first_bus(cur_time + 1, schedule, earliest_timestamp)


def calculate_schedule_start_time(start_time, schedule):
    cur_time = start_time
    increment = 1
    for i, col in enumerate(schedule):
        if col == "x":
            continue
        while (cur_time + i) % col != 0:
            cur_time += increment
        increment *= col
    return cur_time


def parser(inputs):
    earliest_timestamp, schedule = inputs.split("\n")
    earliest_timestamp = int(earliest_timestamp)
    schedule = [int(col) if col.isdigit() else col for col in schedule.split(",")]
    return earliest_timestamp, schedule


@parse_input(parser)
def part1(inputs):
    earliest_timestamp, schedule = inputs
    return catch_first_bus(earliest_timestamp, schedule, earliest_timestamp)


@parse_input(parser)
def part2(inputs):
    earliest_timestamp, schedule = inputs
    return calculate_schedule_start_time(1, schedule)


class Tests202013(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(295, part1("939\n7,13,x,x,59,x,31,19"))

    def test_part2(self):
        self.assertEqual(1068781, part2("939\n7,13,x,x,59,x,31,19"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
