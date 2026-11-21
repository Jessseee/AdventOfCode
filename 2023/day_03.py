# Day 03 of Advent of Code 2023
# Gear Ratios

# The Elf leads us to a gondola. However, it seems to be broken, some parts are missing.
# Luckily the engineer has a schematic. Our task is to find all the part numbers of the
# engine parts, which are any numbers adjacent to a symbol on the schematic. Followed by
# finding the gear ratio, which is the product of two numbers adjacent to a '*' symbol.

import re
import unittest
from itertools import product

from numpy import prod

from aoc.helpers import import_input, parse_input


def get_neighbours(position):
    return [
        tuple(map(sum, zip(position, neighbour))) for neighbour in product([-1, 0, 1], repeat=2) if neighbour != (0, 0)
    ]


@parse_input(lambda x: x.split("\n"))
def solve(schematic):
    # Find position/span of numbers and symbols
    numbers, symbols = [], {}
    for row, string in enumerate(schematic):
        numbers.append({})
        for match in re.finditer(r"\d+", string):
            numbers[row][match.span()] = match.group()
        for match in re.finditer(r"[^.|\w]", string):
            symbols[(row, match.start())] = match.group()

    # Find numbers neighbouring symbols
    sum_part_numbers = sum_gear_ratios = 0
    for position, symbol in symbols.items():
        neighbours = get_neighbours(position)
        matches = {}
        for row, col in neighbours:
            for span, num in numbers[row].items():
                if col in range(*span):
                    matches[(row, span)] = int(num)
        sum_part_numbers += sum(matches.values())

        # Add gear ratio if '*' symbol has exactly two neighbouring numbers
        if symbol == "*" and len(matches) == 2:
            sum_gear_ratios += prod(list(matches.values()))
    return sum_part_numbers, sum_gear_ratios


def part1(inputs):
    return solve(inputs)[0]


def part2(inputs):
    return solve(inputs)[1]


class Tests202303(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(
            4361,
            part1(
                "467..114..\n...*......\n..35..633.\n......#...\n617*......\n.....+.58.\n..592.....\n......755.\n...$.*....\n.664.598.."
            ),
        )

    def test_part2(self):
        self.assertEqual(
            467835,
            part2(
                "467..114..\n...*......\n..35..633.\n......#...\n617*......\n.....+.58.\n..592.....\n......755.\n...$.*....\n.664.598.."
            ),
        )


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
