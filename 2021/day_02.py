# Day 02 of Advent of Code 2021
# Dive!

# We found out that the submarine takes commands like `forward 1`, `down 2`, or `up 3`.
# We note that since we're in a submarine, down and up affect your depth,
# and so they have the opposite result of what we might have expected.

import unittest

import numpy as np

from aoc.helpers import import_input, parse_input


def parser(inputs):
    return [(dir, int(num)) for dir, num in [line.split(" ") for line in inputs.split("\n")]]


@parse_input(parser)
def part1(inputs):
    dirs = {"forward": [1, 0], "up": [0, -1], "down": [0, 1]}
    pos = np.array([0, 0])
    for dir, num in inputs:
        pos += np.array(dirs[dir]) * np.array([num, num])
    return pos[0] * pos[1]


@parse_input(parser)
def part2(inputs):
    dirs = {"forward": [0, 1, 1], "up": [-1, 0, 0], "down": [1, 0, 0]}
    pos = np.array([0, 0, 0])
    for dir, num in inputs:
        pos += np.array(dirs[dir]) * np.array([num, num, num * pos[0]])
    return pos[1] * pos[2]


class Tests202102(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(150, part1("forward 5\ndown 5\nforward 8\nup 3\ndown 8\nforward 2"))

    def test_part2(self):
        self.assertEqual(900, part2("forward 5\ndown 5\nforward 8\nup 3\ndown 8\nforward 2"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
