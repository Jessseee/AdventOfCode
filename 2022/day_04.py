# Day 04 of Advent of Code 2022
# Camp Cleanup

# Before continuing on the camp needs to be cleaned up. Several Elves have been
# assigned to clean sections of the camp in pairs. Each Elf is assigned a part
# of the camp by a range of the camp section ID numbers. However, as the Elves
# compare their section assignment they noticed that many overlap or even contain
# all the other's sections. Our job is to find these section assignments that
# overlap or contain each other from a list of section assignment pairs.

import re
import unittest

from aoc.helpers import import_input, parse_input


def contains(sections1, sections2):
    return in_range(sections1[0], sections2) and in_range(sections1[1], sections2)


def overlaps(sections1, sections2):
    return in_range(sections1[0], sections2) or in_range(sections1[1], sections2)


def in_range(n, range):
    return range[0] <= n <= range[1]


def get_pairs(line):
    pattern = re.compile(r"(\d+-\d+)")
    pair = re.findall(pattern, line)
    return [list(map(int, assignment.split("-"))) for assignment in pair]


@parse_input(lambda x: list(map(get_pairs, x.split("\n"))))
def part1(pairs):
    contained = 0
    for pair in pairs:
        if contains(pair[0], pair[1]) or contains(pair[1], pair[0]):
            contained += 1
    return contained


@parse_input(lambda x: list(map(get_pairs, x.split("\n"))))
def part2(pairs):
    overlapped = 0
    for pair in pairs:
        if overlaps(pair[0], pair[1]) or overlaps(pair[1], pair[0]):
            overlapped += 1
    return overlapped


class Tests202204(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(2, part1("2-4,6-8\n2-3,4-5\n5-7,7-9\n2-8,3-7\n6-6,4-6\n2-6,4-8"))

    def test_part2(self):
        self.assertEqual(4, part2("2-4,6-8\n2-3,4-5\n5-7,7-9\n2-8,3-7\n6-6,4-6\n2-6,4-8"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
