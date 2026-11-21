# Day 09 of Advent of Code 2017
# Stream Processing
import unittest
from enum import Enum

from aoc.helpers import import_input
from aoc.library.display import c


class Stream:
    class CharType(int, Enum):
        GROUP = 35
        GARBAGE = 33
        PLAIN = 37
        IGNORED = 31
        OTHER = 29

    def __init__(self, stream):
        self.stream = stream
        self.group_count = 0
        self.garbage_count = 0
        self.cur_group_depth = 0
        self.garbage = False
        self.ignore = False

    def read(self):
        for char in self.stream:
            char_type = self.eval_char(char)
            print(c(char, char_type), end="")

        print(
            f"\nThe stream contains {c(self.group_count, 32)} groups "
            f"and {c(self.garbage_count, 31)} garbage characters.\n"
        )

    def eval_char(self, char):
        if self.ignore:
            self.ignore = False
            return self.CharType.IGNORED
        if char == "!":
            self.ignore = True
            return self.CharType.IGNORED
        if char == ">":
            self.garbage = False
            return self.CharType.GARBAGE
        if self.garbage:
            self.garbage_count += 1
            return self.CharType.PLAIN
        if char == "<":
            self.garbage = True
            return self.CharType.GARBAGE
        if char == "}":
            self.group_count += self.cur_group_depth
            self.cur_group_depth -= 1
            return self.CharType.GROUP
        if char == "{":
            self.cur_group_depth += 1
            return self.CharType.GROUP
        return self.CharType.OTHER


def solve(inputs):
    stream = Stream(inputs)
    for char in stream.stream:
        stream.eval_char(char)
    return stream.group_count, stream.garbage_count


def part1(inputs):
    return solve(inputs)[0]


def part2(inputs):
    return solve(inputs)[1]


class Tests201709(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(9, part1("{{<ab>},{<ab>},{<ab>},{<ab>}}"))

    def test_part2(self):
        self.assertEqual(10, part2('<{o"i!a,<{i<a>'))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
