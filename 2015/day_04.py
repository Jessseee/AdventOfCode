# Day 4 of Advent of Code 2015
# The Ideal Stocking Stuffer

import hashlib
import unittest

from aoc.helpers import import_input


def solve(inputs, nr_zeros):
    index, hash = 0, ""
    while not hash.startswith("0" * nr_zeros):
        index += 1
        hash = hashlib.md5((inputs + str(index)).encode("utf-8")).hexdigest()
    return index


def part1(inputs):
    return solve(inputs, 5)


def part2(inputs):
    return solve(inputs, 6)


class Tests201503(unittest.TestCase):

    def test_solver(self):
        inputs = "abcdef"
        expected = 609043
        self.assertEqual(expected, solve(inputs, 5))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
