# Day 11 of Advent of Code 2017
# Hex Ed
import unittest

from aoc.helpers import import_input, parse_input
from aoc.library.grid import hexagonal_directions
from aoc.library.tuples import add as add_tuples


def distance(pos):
    return (abs(pos[0]) + abs(pos[0] + pos[1]) + abs(pos[1])) // 2


directions = hexagonal_directions(as_dict=True)


@parse_input(lambda x: x.split(","))
def solve(path):
    position = (0, 0)
    distances = []
    for direction in path:
        position = add_tuples(position, directions[direction])
        dist = distance(position)
        distances.append(dist)
    return distances[-1], max(distances)


def part1(inputs):
    return solve(inputs)[0]


def part2(inputs):
    return solve(inputs)[1]


class Tests201711(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(0, part1("ne,ne,sw,sw"))

    def test_part2(self):
        self.assertEqual(2, part2("ne,ne,sw,sw"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
