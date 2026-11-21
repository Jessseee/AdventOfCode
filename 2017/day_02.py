# Day 02 of Advent of Code 2017
# Corruption Checksum
import unittest
from itertools import permutations

from aoc.helpers import import_input, parse_input


def parser(inputs):
    return [[int(num) for num in row.split("\t")] for row in inputs.split("\n")]


@parse_input(parser)
def part1(inputs):
    return sum([max(row) - min(row) for row in inputs])


@parse_input(parser)
def part2(inputs):
    return sum([[comb[0] // comb[1] for comb in permutations(row, 2) if comb[0] % comb[1] == 0][0] for row in inputs])


class Tests201702(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(18, part1("5\t1\t9\t5\n7\t5\t3\n2\t4\t6\t8"))

    def test_part2(self):
        self.assertEqual(9, part2("5\t9\t2\t8\n9\t4\t7\t3\n3\t8\t6\t5"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
