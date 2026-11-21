# Day 03 of Advent of Code 2016
# Squares With Three Sides

import unittest

from aoc.helpers import import_input, parse_input, integers_from_string


def parser(inputs):
    return [integers_from_string(line) for line in inputs.split("\n")]


def is_correct(triangle):
    triangle = sorted(triangle)
    return triangle[0] + triangle[1] > triangle[2]


@parse_input(parser)
def part1(triangles):
    return sum(map(is_correct, triangles))


@parse_input(parser)
def part2(inputs):
    total = 0
    for x in range(len(inputs[0])):
        for y in range(0, len(inputs), 3):
            total += is_correct([inputs[y][x] for y in range(y, y + 3)])
    return total


class Tests201603(unittest.TestCase):
    inputs = (
        "101 301 501\n"
        "102 302 502\n"
        "103 303 503\n"
        "201 401 601\n"
        "202 402 602\n"
        "203 403 603"
    )

    def test_part1(self):
        expected = 3
        self.assertEqual(expected, part1(self.inputs))

    def test_part2(self):
        expected = 6
        self.assertEqual(expected, part2(self.inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
