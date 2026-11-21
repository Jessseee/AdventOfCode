# Day 04 of Advent of Code 2017
# High-Entropy Passphrases
import unittest

from aoc.helpers import import_input, parse_input


def duplicates(items):
    for i in range(len(items)):
        if items[i] in items[i + 1 :]:
            return 0
    return 1


@parse_input(lambda x: x.split("\n"))
def part1(inputs):
    words = [passphrase.split(" ") for passphrase in inputs]
    return sum(map(duplicates, words))


@parse_input(lambda x: x.split("\n"))
def part2(inputs):
    words = [list(map(sorted, passphrase.split(" "))) for passphrase in inputs]
    return sum(map(duplicates, words))


class Tests201704(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(2, part1("aa bb cc dd ee\naa bb cc dd aa\naa bb cc dd aaa"))

    def test_part2(self):
        self.assertEqual(1, part2("abcde fghij\nabcde xyz ecdab"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
