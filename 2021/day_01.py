# Day 01 of Advent of Code 2021
# Sonar Sweep

# Oh, no! One of the Elves tripped and accidentally sent the sleigh keys flying into the ocean!
# Before we know it, we're inside a submarine the Elves keep ready for situations like this.
# The submarine automatically performed a sonar sweep of the sea floor.
# Each line of the input is a measurement of the sea floor depth ahead of the submarine.

import unittest

from aoc.helpers import import_input, parse_input


def parser(inputs):
    return [int(line.rstrip("\n")) for line in inputs.split("\n")]


@parse_input(parser)
def part1(inputs):
    return sum(inputs[i] < inputs[i + 1] for i in range(len(inputs) - 1))


@parse_input(parser)
def part2(inputs):
    return sum(sum(inputs[i : i + 3]) < sum(inputs[i + 1 : i + 4]) for i in range(len(inputs) - 4))


class Tests202101(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(7, part1("199\n200\n208\n210\n200\n207\n240\n269\n260\n263"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
