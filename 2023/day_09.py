# Day 09 of Advent of Code 2023
# Mirage Maintenance

# After our adventures Camel ride we find ourselves at an oasis. Looking up we see
# another floating island, completely made of metal. This must be where we can get
# the parts to fix the sand machines. However, before we continue our journey we
# notice the delicate ecosystem of the oasis and decide to take some ecological
# readings. We take out our Oasis And Sand Instability Sensor (OASIS) and produce
# a report of some values changing over time. Our task is to create a model that
# extrapolates the values from these historic readings. This way we can help the
# Elfs predict and prevent any environmental instabilities in the future.


import unittest

import numpy as np

from aoc.helpers import import_input, parse_input
from aoc.helpers import integers_from_string as parse_integers


def extrapolate(array):
    diff_table = [array]
    while any(diff_table[-1]):
        diff_table.append(np.diff(diff_table[-1]))
    return sum(diff[-1] for diff in diff_table)


@parse_input(lambda x: list(map(parse_integers, x.split("\n"))))
def part1(histories):
    return sum(extrapolate(history) for history in histories)


@parse_input(lambda x: list(map(parse_integers, x.split("\n"))))
def part2(histories):
    return sum(extrapolate(history[::-1]) for history in histories)


class Tests202309(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(114, part1("0 3 6 9 12 15\n1 3 6 10 15 21\n10 13 16 21 30 45"))

    def test_part2(self):
        self.assertEqual(2, part2("0 3 6 9 12 15\n1 3 6 10 15 21\n10 13 16 21 30 45"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
