# Day 04 of Advent of Code 2016
# Security Through Obscurity

import re
import unittest
from collections import Counter

from aoc.helpers import import_input, parse_input


def parser(inputs):
    return [
        (name, int(id), checksum)
        for *name, id, checksum
        in [re.findall(r"([a-z0-9]+)", line) for line in inputs.split("\n")]
    ]


def check_room(encrypted_name, checksum):
    encrypted_name = sorted("".join(encrypted_name))
    letter_count = Counter(encrypted_name).most_common(5)
    return checksum == "".join([letter for letter, count in letter_count])


def decrypt_name(words, shift):
    return " ".join(["".join([chr((ord(letter) - 97 + shift) % 26 + 97) for letter in word]) for word in words])


@parse_input(parser)
def part1(inputs):
    total = 0
    for encrypted_name, sector_id, checksum in inputs:
        if check_room(encrypted_name, checksum):
            total += sector_id
    return total


@parse_input(parser)
def part2(inputs):
    for encrypted_name, sector_id, checksum in inputs:
        if check_room(encrypted_name, checksum):
            if "northpole" in decrypt_name(encrypted_name, sector_id):
                return sector_id


class Tests201604(unittest.TestCase):
    def test_part1(self):
        inputs = ("aaaaa-bbb-z-y-x-123[abxyz]\n"
                  "a-b-c-d-e-f-g-h-987[abcde]\n"
                  "not-a-real-room-404[oarel]\n"
                  "totally-real-room-200[decoy]")
        expected = 1514
        self.assertEqual(expected, part1(inputs))

    def test_decryption(self):
        inputs = "qzmt-zixmtkozy-ivhz-343[zimth]"
        expected = "very encrypted name"
        self.assertEqual(expected, decrypt_name(*parser(inputs)[0][:2]))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
