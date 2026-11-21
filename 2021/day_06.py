# Day 06 of Advent of Code 2021
# Lanternfish

# A massive school of glowing lanternfish swims past. They must spawn quickly to reach such large
# numbers - maybe exponentially quickly? We should model their growth rate to be sure.
# We make the assumption that a nex lanternfish spawns each 7 days. But, this process cannot
# be synchronized between every lanternfish. luckily our submarine automatically produces a list
# of numbers for all nearby lanternfish, representing the number of days until it spawns.

# First we try our algorithm to model the spawn rate of lanternfish over 80 days.
# After we are sure our algorithm is optimised enough we can find the number
# of lanternfish after 256 days.

import unittest

from aoc.helpers import import_input, parse_input


@parse_input(lambda x: list(map(int, x.split(","))))
def solve(init_fishes, days):
    fishes = [0] * 9
    for i in init_fishes:
        fishes[i] += 1

    for day in range(days):
        spawn = fishes.pop(0)
        fishes[6] += spawn
        fishes.append(spawn)
    return sum(fishes)


def part1(inputs):
    return solve(inputs, 80)


def part2(inputs):
    return solve(inputs, 256)


class Tests202106(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(5934, part1("3,4,3,1,2"))

    def test_part2(self):
        self.assertEqual(26984457539, part2("3,4,3,1,2"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
