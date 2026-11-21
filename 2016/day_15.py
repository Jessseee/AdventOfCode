# Day 15 of Advent of Code 2016
# Timing is Everything

import re
import unittest

from aoc.helpers import import_input, parse_input


def parser(inputs):
    pattern = r"Disc #(\d+) has (\d+) positions; at time=0, it is at position (\d+)."
    return [list(map(int, line)) for line in re.findall(pattern, inputs)]


@parse_input(parser)
def part1(inputs):
    i = 0
    while any([(i + disc[0] + disc[2]) % disc[1] for disc in inputs]):
        i += 1
    return i


@parse_input(parser)
def part2(inputs):
    inputs.append([len(inputs) + 1, 11, 0])
    i = 0
    while any([(i + disc[0] + disc[2]) % disc[1] for disc in inputs]):
        i += 1
    return i


class Tests201615(unittest.TestCase):
    inputs = ("Disc #1 has 5 positions; at time=0, it is at position 4.\n"
              "Disc #2 has 2 positions; at time=0, it is at position 1.")

    def test_part1(self):
        expected = 5
        self.assertEqual(expected, part1(self.inputs))

    def test_part2(self):
        expected = 85
        self.assertEqual(expected, part2(self.inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
