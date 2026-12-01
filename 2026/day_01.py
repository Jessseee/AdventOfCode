# Day 01 of Advent of Code 2026
# Dusty Shed

import unittest
from collections import Counter
from math import prod

from aoc.helpers import import_input, timer

def parser(inputs):
    return list(map(int, inputs.split()))

@timer()
def part1(inputs):
    return prod((x for x, n in Counter(inputs).most_common(3)))


@timer()
def part2(inputs):
    return prod((x for x, n in Counter(inputs).most_common()[-3:]))


class Tests202601(unittest.TestCase):
    inputs = "57\n57\n55\n57\n76\n78\n57\n45\n43\n78\n43\n76\n43\n78\n57\n45\n57\n76\n43\n43\n76"

    def test_part1(self):
        expected = 186276
        self.assertEqual(expected, part1(parser(self.inputs)))

    def test_part2(self):
        expected = 193050
        self.assertEqual(expected, part2(parser(self.inputs)))


if __name__ == "__main__":
    inputs = import_input("\n", int)
    part1(inputs)
    part2(inputs)
