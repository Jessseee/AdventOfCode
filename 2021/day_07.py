# Day 07 of Advent of Code 2021
# The Treachery of Whales

# A giant whale has decided our submarine is its next meal, and it's much faster than we are. There's nowhere to run!
# Luckily, a swarm of crabs (each in their own tiny submarine - it's too deep for them otherwise) zooms in to rescue us!
# They seem to be preparing to blast a hole in the ocean floor; sensors indicate a massive underground cave system
# just beyond where they're aiming!

# The crab submarines all need to be aligned before they'll have enough power to blast a large enough hole for our
# submarine to get through. However, it doesn't look like they'll align before the whale catches us! Maybe we can help?

# There's one major catch - crab submarines can only move horizontally. We quickly make a list of the horizontal
# position of each crab. Crab submarines have limited fuel, so you need to find a way to make all of their
# horizontal positions match while requiring them to spend as little fuel as possible.

import unittest

from aoc.helpers import import_input, parse_input


@parse_input(lambda x: list(map(int, x.split(","))))
def part1(init_pos):
    return min([sum([abs(pos - x) for pos in init_pos]) for x in range(max(init_pos) + 1)])


@parse_input(lambda x: list(map(int, x.split(","))))
def part2(init_pos):
    return min([sum([abs(p - x) * (abs(p - x) + 1) // 2 for p in init_pos]) for x in range(max(init_pos) + 1)])


class Tests202107(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(37, part1("16,1,2,0,4,2,7,1,2,14"))

    def test_part2(self):
        self.assertEqual(168, part2("16,1,2,0,4,2,7,1,2,14"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
