# Day 06 of Advent of Code 2023
# Wait For It

# The ferry brings us across Island Island, however there is no large pile of sand
# in sight. We notice a poster that mentions a boat race, with as grand prize an
# all-expenses-paid trip to Desert Island. That must be where the sand comes from.
# We must win this boat race. However, it turns out to be a model boat race, that
# can is won by traversing the longest distance in the set amount of time. The boats
# are powered up by holding a button, the longer we press the button the farther our
# boat will go. However, the time holding the button counts to our total race time.
# Our task is to find the optimal time to hold the button for to break the current
# race records and win the race.

import unittest

import numpy as np

from aoc.helpers import import_input, parse_input
from aoc.helpers import integers_from_string as parse_integers


def num_wins(a, b):
    minimum = np.round(1 / 2 * (a - np.sqrt(a * a - 4 * b)))
    maximum = np.round(1 / 2 * (a + np.sqrt(a * a - 4 * b)))
    return int(maximum - minimum)


@parse_input(lambda x: list(zip(*map(parse_integers, x.split("\n")))))
def part1(races):
    return np.prod([num_wins(time, dist) for time, dist in races])


@parse_input(lambda x: [int("".join(line.split()[1:])) for line in x.split("\n")])
def part2(inputs):
    time, dist = inputs
    return num_wins(time, dist)


class Tests202306(unittest.TestCase):
    def test_existing_race_rounding(self):
        # Preserve the existing rounding of the quadratic roots.
        inputs = "Time: 7 15 30\nDistance: 9 40 200"
        expected = 270
        self.assertEqual(expected, part1(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
