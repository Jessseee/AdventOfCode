# Day 21 of Advent of Code 2023
# Step Counter


import unittest

import numpy as np
from scipy.interpolate import lagrange

from aoc.helpers import import_input, parse_input
from aoc.library.grid import regular_directions


def steps(path, garden):
    return {
        (y + dy, x + dx)
        for y, x in path
        for dy, dx in regular_directions()
        if garden[(y + dy) % len(garden)][(x + dx) % len(garden)] != "#"
    }


@parse_input(lambda x: np.array(list(map(list, x.split("\n")))))
def part2(garden):
    center = np.floor_divide(garden.shape, 2)
    width = garden.shape[0]

    xs = [center[0], center[0] + width, center[0] + 2 * width]
    ys = []
    nodes = [center]
    for i in range(1, xs[-1] + 1):
        nodes = steps(nodes, garden)
        if i in xs:
            ys.append(len(nodes))
    return round(lagrange(xs, ys)(26501365))


class Tests202321(unittest.TestCase):
    def test_preserves_existing_results(self):
        inputs = "...\n.S.\n..."
        expected = 702322399865956
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 2:", part2(inputs))
