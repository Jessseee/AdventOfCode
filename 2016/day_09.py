# Day 09 of Advent of Code 2016
# Explosives in Cyberspace

import unittest

from aoc.helpers import import_input


def solve(file, recursive=False):
    i = 0
    length = 0
    while i < len(file):
        if file[i] == "(":
            marker, residual = file[i:].split(")", 1)
            seq, n = list(map(int, marker[1:].split("x")))
            if recursive and "(" in residual[:seq]:
                length += solve(residual[:seq], recursive) * n
            else:
                length += seq * n
            i += len(marker) + seq + 1
        else:
            length += 1
            i += 1
    return length


def part1(file):
    return solve(file)


def part2(file):
    return solve(file, recursive=True)


class Tests201609(unittest.TestCase):
    def test_part1(self):
        inputs = "X(8x2)(3x3)ABCY"
        expected = 18
        self.assertEqual(expected, part1(inputs))

    def test_part2(self):
        inputs = "(25x3)(3x3)ABC(2x3)XY(5x2)PQRSTX(18x9)(3x2)TWO(5x7)SEVEN"
        expected = 445
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
