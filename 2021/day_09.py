# Day 09 of Advent of Code 2021
# Smoke Basin

# These caves seem to be lava tubes. Parts are even still volcanically active;
# small hydrothermal vents release smoke into the caves that slowly settles like rain.

# If we can model how the smoke flows through the caves, we might be able to avoid it and be much safer.
# The submarine generates a heightmap of the floor of the nearby caves for us. And we know smoke flows to
# the lowest points on the heightmap. A low point is any locations that are lower than any of its adjacent locations.

import unittest

import numpy as np

from aoc.helpers import import_input, parse_input
from aoc.library.display import c


def print_heightmap(heightmap):
    for row in heightmap:
        for el in row:
            if el < 9:
                print(c(str("~"), 34), end=" ")
            else:
                print(c(str("0"), 33), end=" ")
        print()


def find_low_points(heightmap):
    risk_factor = 0
    low_points = set()
    x_max, y_max = heightmap.shape
    for (x, y), height in np.ndenumerate(heightmap):
        if height == min(heightmap[max(x - 1, 0) : min(x + 2, x_max), max(y - 1, 0) : min(y + 2, y_max)].flatten()):
            risk_factor += height + 1
            low_points.add((x, y))
    return low_points, risk_factor


def find_basin(x, y, heightmap, basin):
    basin.add((x, y))
    x_max, y_max = heightmap.shape
    # recursively search all neighbours in a + pattern and if the height is smaller than 9 add it to the basin.
    for nx, ny in [(max(x - 1, 0), y), (min(x + 1, x_max - 1), y), (x, max(y - 1, 0)), (x, min(y + 1, y_max - 1))]:
        if heightmap[nx, ny] < 9 and (nx, ny) not in basin:
            find_basin(nx, ny, heightmap, basin)
    return basin


def find_all_basins(heightmap, low_points):
    basins = []
    for x, y in low_points:
        basin = find_basin(x, y, heightmap, set())
        basins.append(len(basin))
    return basins


def parser(inputs):
    return np.array([[int(x) for x in y] for y in inputs.split("\n")])


@parse_input(parser)
def part1(heightmap):
    low_points, risk_factor = find_low_points(heightmap)
    return risk_factor


@parse_input(parser)
def part2(heightmap):
    low_points, risk_factor = find_low_points(heightmap)
    basins = find_all_basins(heightmap, low_points)
    return np.prod(sorted(basins, reverse=True)[:3])


class Tests202109(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(15, part1("2199943210\n3987894921\n9856789892\n8767896789\n9899965678"))

    def test_part2(self):
        self.assertEqual(1134, part2("2199943210\n3987894921\n9856789892\n8767896789\n9899965678"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
