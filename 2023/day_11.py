# Day 11 of Advent of Code 2023
# Cosmic Expansion

# Continuing our journey to the Hot Springs we come across an observatory. The Elf running
# the observatory is studying cosmic expansion using the giant telescope. He does not know
# anything about the missing machine parts, but he can point us towards the Hot Springs if
# we can help him with today's observation analysis. Our task is to calculate the distance
# between stars taking into account an amount of cosmic expansion in the empty space between.

import unittest
from itertools import combinations

import numpy as np

from aoc.helpers import import_input, parse_input
from aoc.library.grid import manhattan_distance


def get_expansion(star_map, expansion):
    space_map = np.ones(star_map.shape, dtype=int)
    empty_rows = np.array([i for i, row in enumerate(star_map[:]) if not row.any()])
    empty_cols = np.array([i for i, col in enumerate(star_map.T[:]) if not col.any()])
    space_map[empty_rows] = expansion
    space_map[:, empty_cols] = expansion
    return space_map


def get_stars(star_map, expansion):
    space_map = get_expansion(star_map, expansion)
    stars = [(sum(space_map[:row, col]), sum(space_map[row, :col])) for row, col in np.argwhere(star_map)]
    return stars


def sum_distances(stars):
    distance = np.int64()
    for star1, star2 in combinations(stars, 2):
        distance += manhattan_distance(star1, star2)
    return distance


def parser(inputs):
    return np.array([[x == "#" for x in row] for row in inputs.split("\n")])


@parse_input(parser)
def part1(star_map):
    return sum_distances(get_stars(star_map, 2))


@parse_input(parser)
def part2(star_map):
    return sum_distances(get_stars(star_map, 100000))


class Tests202311(unittest.TestCase):
    def test_preserves_existing_results(self):
        inputs = "#..\n...\n..#"
        expected = (6, 200002)
        self.assertEqual(expected, (part1(inputs), part2(inputs)))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
