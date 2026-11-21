# Day 06 of Advent of Code 2022
# Tuning Trouble

# As we finally start the expedition on foot, we are given an old and rusty
# communication device. It barely works, but it is still able to receive a
# seemingly-random stream of characters. Our job is to add a subroutine to the
# device to detect start-of-packet and start-of-message markers in the data stream.
# The start-of-packet markers consist of 4 characters that are all different.
# Similarly, the start-of-message marker consists of 14 different characters.
# We need to find out when the first of these markers are send in the incoming
# transmission.

import unittest

from aoc.helpers import import_input


def find_marker(signal, marker_len):
    for char in range(marker_len - 1, len(signal)):
        marker = set(signal[char - marker_len : char])
        if len(marker) == marker_len:
            return char, marker


def part1(inputs):
    chars, marker = find_marker(inputs, 4)
    return chars


def part2(inputs):
    chars, marker = find_marker(inputs, 14)
    return chars


class Tests202206(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(7, part1("mjqjpqmgbljsphdztnvjfqwrcgsmlb"))

    def test_part2(self):
        self.assertEqual(19, part2("mjqjpqmgbljsphdztnvjfqwrcgsmlb"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
