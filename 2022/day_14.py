# Day 14 of Advent of Code 2022
# Regolith Reservoir

# The distress signal seems to come from a cave system hidden behind a waterfall. However, when we enter the
# caves the ground starts rumbling and sand starts flowing into the cave. Our job is to find out where the
# sand will settle down.

import unittest
from enum import IntEnum
from math import inf

import numpy as np

from aoc.helpers import import_input, parse_input


class Cell(IntEnum):
    EMPTY = 0
    SAND = 1
    ROCK = 2


class Cave:
    def __init__(self, paths, floor=False):
        col_min = inf
        col_max = row_max = 0
        for path in paths:
            for point in path:
                col_min = min(col_min, point[0])
                col_max = max(col_max, point[0])
                row_max = max(row_max, point[1])

        col_min -= row_max
        col_max += row_max
        row_max += 2

        self.cells = np.zeros((row_max + 1, col_max - col_min), int)
        for path in paths:
            for i in range(1, len(path)):
                p1 = {"col": path[i - 1][0] - col_min, "row": path[i - 1][1] + 1}
                p2 = {"col": path[i][0] - col_min, "row": path[i][1] + 1}
                for col in range(min(p1["col"], p2["col"]) - 1, max(p1["col"], p2["col"])):
                    for row in range(min(p1["row"], p2["row"]) - 1, max(p1["row"], p2["row"])):
                        self.cells[row, col] = Cell.ROCK
        if floor:
            self.cells[row_max, :] = Cell.ROCK

        self.col_min, self.col_max, self.row_max = col_min, col_max, row_max
        self.sand = [self.new_grain()]

    def new_grain(self):
        return {"col": 500 - self.col_min - 1, "row": 0}

    def drop_sand(self):
        while True:
            grain = self.sand[-1]
            next_pos = {"col": grain["col"], "row": grain["row"] + 1}
            self.cells[grain["row"], grain["col"]] = 0
            if next_pos["row"] > self.row_max:
                return self.finish()
            elif self.cells[next_pos["row"], next_pos["col"]] == Cell.EMPTY:
                grain["row"] += 1
            elif self.cells[next_pos["row"], next_pos["col"] - 1] == Cell.EMPTY:
                grain["col"] -= 1
                grain["row"] += 1
            elif self.cells[next_pos["row"], next_pos["col"] + 1] == Cell.EMPTY:
                grain["col"] += 1
                grain["row"] += 1
            else:
                self.cells[grain["row"], grain["col"]] = Cell.SAND
                self.sand.append(self.new_grain())
                if self.sand[-1] == self.sand[-2]:
                    return self.finish()
            self.cells[grain["row"], grain["col"]] = Cell.SAND

    def finish(self):
        return len(self.sand) - 1


def parse_path(path):
    return [list(map(int, point.split(","))) for point in path.split(" -> ")]


@parse_input(lambda x: list(map(parse_path, x.split("\n"))))
def part1(paths):
    cave = Cave(paths, False)
    return cave.drop_sand()


@parse_input(lambda x: list(map(parse_path, x.split("\n"))))
def part2(paths):
    cave = Cave(paths, True)
    return cave.drop_sand()


class Tests202214(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(24, part1("498,4 -> 498,6 -> 496,6\n503,4 -> 502,4 -> 502,9 -> 494,9"))

    def test_part2(self):
        self.assertEqual(93, part2("498,4 -> 498,6 -> 496,6\n503,4 -> 502,4 -> 502,9 -> 494,9"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
