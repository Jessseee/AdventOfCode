# Day 03 of Advent of Code 2021
# Binary Diagnostic

# The submarine has been making some odd creaking noises, so we ask it to produce a diagnostic report just in case.
# The diagnostic report consists of a list of binary numbers which, when decoded properly, can tell you many useful
# things about the conditions of the submarine.

import unittest
from collections import Counter

from aoc.helpers import import_input, parse_input


def find_power_consumption(inputs):
    """
    :param list inputs: The original input
    :return: The calculated power consumption
    """
    counter = [[0, 0] for _ in range(12)]
    for line in inputs:
        for i, bit in enumerate(line):
            counter[i][int(bit)] += 1
    gamma = ""
    epsilon = ""
    for bits in counter:
        gamma += str(bits.index(max(bits)))
        epsilon += str(bits.index(min(bits)))
    gamma = int(gamma, 2)
    epsilon = int(epsilon, 2)
    return gamma * epsilon


def find_rating(inputs: list, crit: int) -> int:
    """
    :param list inputs: The original input
    :param int crit: Should get min/max value
    :return: The calculated rating
    """
    i = 0
    while len(inputs) > 1:
        bits = Counter([line[i] for line in inputs])
        if bits["0"] == bits["1"]:
            bit = ["1", "0"][crit]
        else:
            bit = bits.most_common()[crit][0]
        inputs = [line for line in inputs if line[i] == bit]
        i += 1
    return int(inputs[0], 2)


@parse_input(lambda x: x.split("\n"))
def part1(inputs):
    return find_power_consumption(inputs)


@parse_input(lambda x: x.split("\n"))
def part2(inputs):
    oxygen_rating = find_rating(inputs, 0)
    c02_rating = find_rating(inputs, -1)
    return oxygen_rating * c02_rating


class Tests202103(unittest.TestCase):
    def test_part2(self):
        self.assertEqual(
            230, part2("00100\n11110\n10110\n10111\n10101\n01111\n00111\n11100\n10000\n11001\n00010\n01010")
        )

    def test_existing_fixed_bit_width(self):
        # Preserve the existing 12-bit calculation for shorter inputs.
        inputs = "00100\n11110\n10110\n10111\n10101\n01111\n00111\n11100\n10000\n11001\n00010\n01010"
        expected = 3244032
        self.assertEqual(expected, part1(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
