# Day 02 of Advent of Code 2023
# Cube Conundrum

# After being launched by the Elves we find ourselves on an island in the sky.
# An Elf explains that we arrived at Snow Island, however it is quite a walk
# to the snow production facilities. The Elf suggests we play a game on the
# way there. They show us a small bag with red, green and blue cubes. Three
# times per round of the game the Elf pulls out a number of cubes. Our goal is
# to find out which games are possible given a number of cubes in the bag and
# what the minimum number of cubes is that is required for a given game.

import re
import unittest

import numpy as np

from aoc.helpers import import_input, parse_input


def parse_game(line):
    cubes = {}
    for n, c in [ball.split(" ") for ball in re.findall(r"(\d+ \w+)", line)]:
        cubes[c] = max(int(n), cubes.get(c, 0))
    return cubes


def validate_game(i, game, bag):
    if any([number > bag[color] for color, number in game.items()]):
        return 0
    return i


@parse_input(lambda x: list(map(parse_game, x.split("\n"))))
def part1(games):
    bag = dict(red=12, green=13, blue=14)
    valid_games = 0
    for i, game in enumerate(games, start=1):
        valid_games += validate_game(i, game, bag)
    return valid_games


@parse_input(lambda x: list(map(parse_game, x.split("\n"))))
def part2(games):
    powers = 0
    for i, game in enumerate(games, start=1):
        powers += np.prod(list(game.values()))
    return powers


class Tests202302(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(1, part1("Game 1: 3 blue, 4 red; 1 red, 2 green, 6 blue; 2 green"))

    def test_part2(self):
        self.assertEqual(48, part2("Game 1: 3 blue, 4 red; 1 red, 2 green, 6 blue; 2 green"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
