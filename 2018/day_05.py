# Day 05 of Advent of Code 2018
# Alchemical Reduction
import math
import unittest

from aoc.helpers import import_input


def react(polymer):
    chars = set(str.lower(polymer))
    while True:
        before = len(polymer)
        for char in chars:
            polymer = polymer.replace(char + str.upper(char), "")
            polymer = polymer.replace(str.upper(char) + char, "")
        if len(polymer) == before:
            return len(polymer)


def part1(inputs):
    return react(inputs)


def part2(inputs):
    shortest = math.inf
    for char in set(str.lower(inputs)):
        polymer = inputs
        polymer = polymer.replace(char, "")
        polymer = polymer.replace(str.upper(char), "")
        if (reacted := react(polymer)) < shortest:
            shortest = reacted
    return shortest


class Tests201805(unittest.TestCase):
    def test_part1(self):
        inputs = "dabAcCaCBAcCcaDA"
        expected = 10
        self.assertEqual(expected, part1(inputs))

    def test_part2(self):
        inputs = "dabAcCaCBAcCcaDA"
        expected = 4
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
