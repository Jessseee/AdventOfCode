# Day 12 of Advent of Code 2016
# Leonardo's Monorail

import unittest

from aoc.helpers import import_input, parse_input


@parse_input(lambda x: [x.split(" ") for x in x.split("\n")])
def solve(instructions, registers):
    def reg_or_int(value):
        return int(value) if value.isnumeric() else registers[value]

    cursor = 0
    step = 0
    while cursor < len(instructions):
        instruction, *values = instructions[cursor]
        match instruction:
            case "jnz":
                if reg_or_int(values[0]) != 0:
                    cursor += int(values[1]) - 1
            case "cpy":
                registers[values[1]] = reg_or_int(values[0])
            case "inc":
                registers[values[0]] += 1
            case "dec":
                registers[values[0]] -= 1
        cursor += 1
        step += 1
    return registers["a"]


def part1(instructions):
    return solve(instructions, {"a": 0, "b": 0, "c": 0, "d": 0})


def part2(instructions):
    return solve(instructions, {"a": 0, "b": 0, "c": 1, "d": 0})


class Tests201612(unittest.TestCase):
    inputs = "cpy 41 a\ninc a\ninc a\ndec a\njnz a 2\ndec a"

    def test_part1(self):
        expected = 42
        self.assertEqual(expected, part1(self.inputs))

    def test_part2(self):
        expected = 42
        self.assertEqual(expected, part2(self.inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
