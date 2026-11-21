# Day 01 of Advent of Code 2020
# Fix your expense report

import itertools as itr
import unittest

import numpy as np

from aoc.helpers import import_input, parse_input


def find_sum_with_result(integers, nr, result):
    for items in itr.combinations(integers, nr):
        if sum(items) == result:
            return np.prod(np.array(items))


@parse_input(lambda x: list(map(int, x.splitlines())))
def part1(integers):
    return find_sum_with_result(integers, 2, 2020)


@parse_input(lambda x: list(map(int, x.splitlines())))
def part2(integers):
    return find_sum_with_result(integers, 3, 2020)


class Tests202001(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(514579, part1("1721\n979\n366\n299\n675\n1456"))

    def test_part2(self):
        self.assertEqual(241861950, part2("1721\n979\n366\n299\n675\n1456"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
