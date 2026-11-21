# Day 05 of Advent of Code 2017
# A Maze of Twisty Trampolines, All Alike
import unittest

from aoc.helpers import import_input, parse_input


def traverse_instructions(instructions, increment):
    cursor = 0
    steps = 0

    while 0 <= cursor < len(instructions):
        prev = cursor
        cursor += instructions[cursor]
        instructions[prev] += increment(instructions[prev])
        steps += 1
    return steps


@parse_input(lambda x: list(map(int, x.split("\n"))))
def part1(instructions):
    return traverse_instructions(instructions.copy(), lambda x: 1)


@parse_input(lambda x: list(map(int, x.split("\n"))))
def part2(instructions):
    return traverse_instructions(instructions.copy(), lambda x: -1 if x >= 3 else 1)


class Tests201705(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(5, part1("0\n3\n0\n1\n-3"))

    def test_part2(self):
        self.assertEqual(10, part2("0\n3\n0\n1\n-3"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
