# Day 13 of Advent of Code 2016
# A Maze of Twisty Little Cubicles

import unittest

from aoc.helpers import import_input, parse_input
from aoc.library.grid import dijkstra_search, regular_directions, flood_fill


def is_wall(x, y, bias):
    value = x * x + 3 * x + 2 * x * y + y + y * y
    value += bias
    value = sum(map(int, "{0:b}".format(value)))
    return value % 2 != 0


def get_neighbours(bias):
    return lambda x, y: [
        (x + dx, y + dy) for dx, dy in regular_directions()
        if min(x + dx, y + dy) >= 0 and not is_wall(x + dx, y + dy, bias)
    ]


@parse_input(int)
def part1(bias, target):
    shortest_path = dijkstra_search((1, 1), target, neighbours=get_neighbours(bias))
    return len(shortest_path) - 1


@parse_input(int)
def part2(bias):
    rooms = flood_fill((1, 1), 50, neighbours=get_neighbours(bias))
    return len(rooms)


class Tests201613(unittest.TestCase):
    inputs = "10"

    def test_part1(self):
        expected = 11
        self.assertEqual(expected, part1(self.inputs, (7, 4)))

    def test_part2(self):
        expected = 115
        self.assertEqual(expected, part2(self.inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs, (31, 39)))
    print("part 2:", part2(inputs))
