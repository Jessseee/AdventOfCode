# Day 08 of Advent of Code 2016
# Two-Factor Authentication

import re
import unittest

import numpy as np

from aoc.helpers import import_input, parse_input


@parse_input(lambda x: [line.split(" ", 1) for line in x.split("\n")])
def solve(inputs, rows, cols):
    screen = np.zeros((rows, cols), int)
    for instruction, value in inputs:
        if instruction == "rect":
            col, row = value.split("x")
            screen[: int(row), : int(col)] = 1
        else:
            axis, pos, value = re.search(r"([x|y])=(\d+) by (\d+)", value).groups()
            if axis == "y":
                screen[int(pos), :] = np.roll(screen[int(pos), :], int(value))
            else:
                screen[:, int(pos)] = np.roll(screen[:, int(pos)], int(value))
    return screen


class Tests201608(unittest.TestCase):
    def test_part1(self):
        inputs = "rect 3x2\nrotate column x=1 by 1\nrotate row y=0 by 4\nrotate column x=1 by 1"
        expected = 6
        screen = solve(inputs, 3, 7)
        self.assertEqual(expected, screen.sum())

    def test_part2(self):
        inputs = "rect 3x2\nrotate column x=1 by 1\nrotate row y=0 by 4\nrotate column x=1 by 1"
        expected = ".#..#.#\n#.#....\n.#....."
        expected = np.array(np.array([list(line) for line in expected.split("\n")]) == "#", dtype=int)
        screen = solve(inputs, 3, 7)
        self.assertEqual(expected.tolist(), screen.tolist())


if __name__ == "__main__":
    inputs = import_input()
    screen = solve(inputs, 6, 50)
    print("part 1:", screen.sum())
    print("part 2:\n", screen)
