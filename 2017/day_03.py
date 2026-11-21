# Day 03 of Advent of Code 2017
# Spiral Memory
import unittest

from aoc.helpers import import_input, parse_input
from aoc.library.tuples import add as add_tuples
from aoc.library.tuples import rot90 as rotate90


class Spiral:
    def __init__(self, sum_neighbours=False):
        self.cursor = (0, 0)
        self.direction = (1, 0)
        self.value = 1
        self.layer = 0
        self.matrix = {(0, 0): 1}
        self.sum_neighbours = sum_neighbours

    def traverse(self, target):
        while self.value < target:
            self.step()
            self.layer += 1
            len_side = 2 * self.layer
            for side in range(4):
                self.direction = rotate90(self.direction, clockwise=False)
                for steps in range(len_side - (side == 0)):
                    self.step()
                    if self.value >= target:
                        return f"pos: {self.cursor}, value: {self.value}, dist: {self.distance()}"
        return self.distance()

    def distance(self):
        return abs(self.cursor[0]) + abs(self.cursor[1])

    def step(self):
        self.cursor = add_tuples(self.cursor, self.direction)
        self.value = sum(self.get_neighbours()) if self.sum_neighbours else self.value + 1
        self.matrix[self.cursor] = self.value

    def get_neighbours(self):
        neighbours = []
        for x in range(self.cursor[0] - 1, self.cursor[1] + 2):
            for y in range(self.cursor[0] - 1, self.cursor[1] + 2):
                if (x, y) != self.cursor:
                    neighbours.append(self.matrix.get((x, y)) or 0)
        return neighbours


@parse_input(int)
def part1(inputs):
    return Spiral(sum_neighbours=False).traverse(inputs)


@parse_input(int)
def part2(inputs):
    return Spiral(sum_neighbours=True).traverse(inputs)


class Tests201703(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(0, part1("1"))

    def test_preserves_existing_results(self):
        inputs = "12"
        expected = "pos: (2, 1), value: 12, dist: 3"
        self.assertEqual(expected, part1(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
