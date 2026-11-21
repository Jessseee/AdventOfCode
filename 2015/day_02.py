# Day 2 of Advent of Code 2015
# I Was Told There Would Be No Math

import unittest

from aoc.helpers import import_input, parse_input


def parser(inputs):
    return [tuple(map(int, shape.split("x"))) for shape in inputs.split("\n")]


@parse_input(parser)
def part1(inputs):
    total = 0
    for length, width, height in inputs:
        sides = [(length * width), (width * height), (height * length)]
        slack = min(sides)
        surface = 2 * sum(sides)
        total += surface + slack
    return total


@parse_input(parser)
def part2(inputs):
    total = 0
    for length, width, height in inputs:
        smallest_perimeter = 2 * sum(sorted([length, width, height])[:2])
        volume = length * width * height
        total += smallest_perimeter + volume
    return total


class Tests201502(unittest.TestCase):

    def test_part1(self):
        inputs = "1x1x10"
        expected = 43
        self.assertEqual(expected, part1(inputs))

    def test_part2(self):
        inputs = "2x3x4"
        expected = 34
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
