# Day 01 of Advent of Code 2016
# No Time for a Taxicab

import unittest

from aoc.helpers import import_input, parse_input
from aoc.library import tuples
from aoc.library.grid import manhattan_distance


def parser(inputs):
    return [(instruction[0] == "R", int("".join(instruction[1:]))) for instruction in inputs.split(", ")]


@parse_input(parser)
def part1(instructions):
    position, direction = (0, 0), (0, 1)
    for clockwise, distance in instructions:
        direction = tuples.rot90(direction, clockwise=clockwise)
        for _ in range(distance):
            position = tuples.add(position, direction)
    return manhattan_distance(position)


@parse_input(parser)
def part2(instructions):
    position, direction = (0, 0), (0, 1)
    visited = set()
    for clockwise, distance in instructions:
        direction = tuples.rot90(direction, clockwise=clockwise)
        for _ in range(distance):
            position = tuples.add(position, direction)
            if position in visited:
                return manhattan_distance(position)
            visited.add(position)


class Tests201601(unittest.TestCase):
    def test_part1(self):
        inputs = "R5, L5, R5, R3"
        expected = 12
        self.assertEqual(expected, part1(inputs))

    def test_part2(self):
        inputs = "R8, R4, R4, R8"
        expected = 4
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
