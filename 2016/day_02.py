# Day 02 of Advent of Code 2016
# Bathroom Security

import unittest

from aoc.helpers import import_input, parse_input
from aoc.library import tuples


def parse_keypad(keypad):
    return [list(row) for row in keypad.split("\n")]


@parse_input(lambda x: [c for c in x.split("\n")])
def get_keypad_code(keypad, inputs, start_pos):
    keypad = parse_keypad(keypad)
    dirs = {"U": (-1, 0), "R": (0, 1), "D": (1, 0), "L": (0, -1)}
    pos = start_pos
    code = ""
    for line in inputs:
        for key in line:
            new_pos = tuples.add(pos, dirs[key])
            if 0 <= new_pos[0] <= len(keypad) - 1 and 0 <= new_pos[1] <= len(keypad[0]) - 1:
                if keypad[new_pos[0]][new_pos[1]] != " ":
                    pos = new_pos
        code += keypad[pos[0]][pos[1]]
    return code


def part1(inputs):
    keypad = "123\n456\n789"
    return get_keypad_code(keypad, inputs, (1, 1))


def part2(inputs):
    keypad = "  1  \n 234 \n56789\n ABC \n  D  "
    return get_keypad_code(keypad, inputs, (2, 0))


class Tests201602(unittest.TestCase):
    inputs = "ULL\nRRDDD\nLURDL\nUUUUD"

    def test_part1(self):
        expected = "1985"
        self.assertEqual(expected, part1(self.inputs))

    def test_part2(self):
        expected = "5DB3"
        self.assertEqual(expected, part2(self.inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
