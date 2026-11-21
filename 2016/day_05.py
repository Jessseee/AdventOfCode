# Day 05 of Advent of Code 2016
# How About a Nice Game of Chess?

import unittest
from hashlib import md5

from aoc.helpers import import_input


def part1(door_id):
    password = []
    i = 0
    while True:
        bstr = bytes(door_id + str(i), "utf-8")
        hex = str(md5(bstr).hexdigest())
        if hex.startswith("00000"):
            password.append(hex[5])
        if len(password) == 8:
            return "".join(password)
        i += 1


def part2(door_id):
    password = ["_"] * 8

    i = 0
    while "_" in password:
        bstr = bytes(door_id + str(i), "utf-8")
        hex = str(md5(bstr).hexdigest())
        i += 1
        if hex.startswith("00000"):
            if hex[5].isnumeric() and int(hex[5]) < 8 and password[int(hex[5])] == "_":
                password[int(hex[5])] = hex[6]
    return "".join(password)


class Tests201605(unittest.TestCase):
    def test_part1(self):
        inputs = "abc"
        expected = "18f47a30"
        self.assertEqual(expected, part1(inputs))

    def test_part2(self):
        inputs = "abc"
        expected = "05ace8e3"
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
