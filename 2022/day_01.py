# Day 01 of Advent of Code 2022
# Calorie Counting

# To collect star fruit for Santa's reindeer the elves must go on an expedition into the grove
# where this magical fruit can be plucked. On this expedition the elves each bring a number of snacks,
# it is important that they eat enough calories to survive the expedition. Our task is to make an
# inventory of all the snacks the elves have brought and find which elves carry the most calories.

import unittest

from aoc.helpers import import_input, parse_input


def sum_calories(snacks):
    return sum(map(int, snacks.split("\n")))


@parse_input(lambda x: list(map(sum_calories, x.split("\n\n"))))
def part1(elves):
    ranked = sorted(elves, reverse=True)
    return ranked[0]


@parse_input(lambda x: list(map(sum_calories, x.split("\n\n"))))
def part2(elves):
    ranked = sorted(elves, reverse=True)
    return sum(ranked[:3])


class Tests202201(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(24000, part1("1000\n2000\n3000\n\n4000\n\n5000\n6000\n\n7000\n8000\n9000\n\n10000"))

    def test_part2(self):
        self.assertEqual(45000, part2("1000\n2000\n3000\n\n4000\n\n5000\n6000\n\n7000\n8000\n9000\n\n10000"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
