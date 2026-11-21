# Day 06 of Advent of Code 2016
# Signals and Noise

import unittest
from collections import Counter

from aoc.helpers import import_input, parse_input


def parser(messages):
    return [list(line) for line in messages.split("\n")]


@parse_input(parser)
def part1(inputs):
    word = ""
    for col in range(len(inputs[0])):
        letters = [inputs[row][col] for row in range(len(inputs))]
        word += Counter(letters).most_common()[0][0]
    return word


@parse_input(parser)
def part2(inputs):
    word = ""
    for col in range(len(inputs[0])):
        letters = [inputs[row][col] for row in range(len(inputs))]
        word += Counter(letters).most_common()[-1][0]
    return word


class Tests201606(unittest.TestCase):
    inputs = (
        "eedadn\n"
        "drvtee\n"
        "eandsr\n"
        "raavrd\n"
        "atevrs\n"
        "tsrnev\n"
        "sdttsa\n"
        "rasrtv\n"
        "nssdts\n"
        "ntnada\n"
        "svetve\n"
        "tesnvt\n"
        "vntsnd\n"
        "vrdear\n"
        "dvrsen\n"
        "enarar"
    )

    def test_part1(self):
        expected = "easter"
        self.assertEqual(expected, part1(self.inputs))

    def test_part2(self):
        expected = "advent"
        self.assertEqual(expected, part2(self.inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
