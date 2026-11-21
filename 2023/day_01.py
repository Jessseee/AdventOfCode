# Day 01 of Advent of Code 2023
# Trebuchet?!

# To inspect the sky for snow the Elves want to launch us with a trebuchet.
# However, their calibration document seems to be amended. The newly-improved
# document consists of lines of text that each contain a calibration value.
# Our task is to find the correct calibration values by combining the first
# and last digit in each line.

import re
import unittest

from aoc.helpers import import_input, parse_input

digits = dict(one="1", two="2", three="3", four="4", five="5", six="6", seven="7", eight="8", nine="9")
pattern = r"(?=(one|two|three|four|five|six|seven|eight|nine|\d))"


def str_to_digit(string):
    return string if string.isdigit() else digits[string]


def parse_line(line):
    digits = list(map(str_to_digit, re.findall(pattern, line)))
    return int(digits[0] + digits[-1])


@parse_input(lambda x: list(map(parse_line, x.split("\n"))))
def part2(inputs):
    return sum(inputs)


class Tests202301(unittest.TestCase):
    def test_part2(self):
        self.assertEqual(
            281,
            part2("two1nine\neightwothree\nabcone2threexyz\nxtwone3four\n4nineeightseven2\nzoneight234\n7pqrstsixteen"),
        )


if __name__ == "__main__":
    inputs = import_input()
    print("part 2:", part2(inputs))
