# Day 01 of Advent of Code 2017
# Inverse Captcha
import unittest

from aoc.helpers import import_input, parse_input


def solve(inputs, interval):
    return sum([inputs[i] for i in range(len(inputs) - 1, -2, -1) if inputs[i] == inputs[i - interval]])


@parse_input(lambda x: list(map(int, x)))
def part1(inputs):
    return solve(inputs, 1)


@parse_input(lambda x: list(map(int, x)))
def part2(inputs):
    return solve(inputs, len(inputs) // 2)


class Tests201701(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(0, part1("1234"))

    def test_part2(self):
        self.assertEqual(0, part2("1221"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
