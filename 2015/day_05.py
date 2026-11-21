# Day 6 of Advent of Code 2015
# Doesn't He Have Intern-Elves For This?

import re
import unittest

from aoc.helpers import import_input, parse_input


@parse_input(str.split)
def part1(inputs):
    rules = [
        re.compile(r"^(?!.*(ab|cd|pq|xy)).*$"),
        re.compile(r"^(.*[aeiou].*[aeiou].*[aeiou].*)$"),
        re.compile(r"^.*(.)\1.*$"),
    ]
    return len([line for line in inputs if all([bool(rule.match(line)) for rule in rules])])


@parse_input(str.split)
def part2(inputs):
    rules = [re.compile(r"^.*(..).*\1.*$"), re.compile(r"^.*(.).\1.*$")]
    return len([line for line in inputs if all([bool(rule.match(line)) for rule in rules])])


class Tests201503(unittest.TestCase):

    def test_part1(self):
        inputs = (
            "ugknbfddgicrmopn\n"
            "aaa\n"
            "jchzalrnumimnmhp\n"
            "haegwjzuvuyypxyu\n"
            "dvszwmarrgswjxmb"
        )
        expected = 2
        self.assertEqual(expected, part1(inputs))

    def test_part2(self):
        inputs = (
            "qjhvhtzxzqqjkmpb\n"
            "xxyxx\n"
            "uurcxstgmygtbstg\n"
            "ieodomkazucvgmuy"
        )
        expected = 2
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
