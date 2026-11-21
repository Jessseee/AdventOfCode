# Day 1 of Advent of Code 2015
# Not Quite Lisp

import unittest

from aoc.helpers import import_input


def part1(inputs):
    return sum([1 if direction == "(" else -1 for i, direction in enumerate(inputs)])


def part2(inputs):
    counter = 0
    for i, direction in enumerate(inputs):
        counter += 1 if direction == "(" else -1
        if counter == -1:
            return i + 1


class Tests201501(unittest.TestCase):

    def test_part1(self):
        inputs = ")())())"
        expected = -3
        self.assertEqual(expected, part1(inputs))

    def test_part2(self):
        inputs = "()())"
        expected = 5
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
