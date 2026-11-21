# Day 16 of Advent of Code 2016
# Dragon Checksum

import unittest

import numpy as np

from aoc.helpers import import_input, parse_input


def parser(inputs):
    return np.array(list(map(int, inputs)), dtype=bool)


def fill_disk(data, disk_size):
    while len(data) < disk_size:
        inverse = np.invert(data[::-1])
        data = np.array([*data, False, *inverse])
    data = data[:disk_size]

    checksum = data
    while True:
        new_checksum = []
        for i in range(0, len(checksum) - 1, 2):
            new_checksum.append(checksum[i] == checksum[i + 1])
        checksum = new_checksum
        if len(checksum) % 2 != 0:
            break
    return "".join(map(str, np.array(checksum).astype(int)))


@parse_input(parser)
def part1(inputs):
    return fill_disk(inputs, 272)


@parse_input(parser)
def part2(inputs):
    return fill_disk(inputs, 35651584)


class Tests201616(unittest.TestCase):
    def test_fill_disk(self):
        inputs = "110010110100"
        expected = "100"
        self.assertEqual(expected, fill_disk(parser(inputs), 12))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
