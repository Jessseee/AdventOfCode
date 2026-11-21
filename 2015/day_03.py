# Day 3 of Advent of Code 2015
# Perfectly Spherical Houses in a Vacuum

import unittest

from aoc.helpers import import_input


class Santa:
    def __init__(self):
        self.pos = [0, 0]

    def move(self, direction):
        if direction == "^":
            self.pos[1] += 1
        elif direction == ">":
            self.pos[0] += 1
        elif direction == "v":
            self.pos[1] -= 1
        elif direction == "<":
            self.pos[0] -= 1
        return tuple(self.pos)


def part1(inputs):
    visited = {(0, 0)}
    santa = Santa()
    for i, direction in enumerate(inputs):
        visited.add(santa.move(direction))
    return len(visited)


def part2(inputs):
    visited = {(0, 0)}
    real_santa = Santa()
    robo_santa = Santa()
    for i, direction in enumerate(inputs):
        if i % 2 == 0:
            visited.add(real_santa.move(direction))
        else:
            visited.add(robo_santa.move(direction))
    return len(visited)


class Tests201503(unittest.TestCase):

    def test_part1(self):
        inputs = "^v^v^v^v^v"
        expected = 2
        self.assertEqual(expected, part1(inputs))

    def test_part2(self):
        inputs = "^v^v^v^v^v"
        expected = 11
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
