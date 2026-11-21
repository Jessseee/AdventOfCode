# Day 14 of Advent of Code 2016
# One-Time Pad

import hashlib
import re
import unittest
from copy import copy

from aoc.helpers import import_input


def create_hash(value, stretch):
    result = copy(value)
    for _ in range(stretch + 1):
        result = hashlib.md5(result.encode("utf-8")).hexdigest()
    return result


def find_keys(salt, stretch=0):
    hashes = []
    keys = 0
    i = 0
    while True:
        if i >= len(hashes):
            hashes.append(create_hash(salt + str(i), stretch))
        # Match *exactly* 3 of the same character
        if match := re.search(r"(.)\1\1", hashes[i]):
            j = 1
            while j <= 1000:
                if i + j >= len(hashes):
                    hashes.append(create_hash(salt + str(i + j), stretch))
                # Match *exactly* 5 of the same character
                if re.search(rf"({match.group(1)})\1\1\1\1", hashes[i + j]):
                    keys += 1
                    break
                j += 1
        if keys == 64:
            return i
        i += 1


def part1(salt):
    return find_keys(salt)


def part2(salt):
    return find_keys(salt, 2016)


class Tests201614(unittest.TestCase):
    inputs = "abc"

    def test_part1(self):
        expected = 22728
        self.assertEqual(expected, part1(self.inputs))

    def test_part2(self):
        expected = 22551
        self.assertEqual(expected, part2(self.inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
