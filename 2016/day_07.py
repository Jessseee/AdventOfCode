# Day 07 of Advent of Code 2016
# Internet Protocol Version 7

import re
import unittest

from aoc.helpers import import_input, parse_input


@parse_input(str.split)
def part1(addresses):
    total = 0
    for address in addresses:
        hypernet_sequences = re.findall(r"\[[a-z]+\]", address)
        pattern = r"(?=([a-z])([a-z])\2\1)"
        abba_in_hypernet_sequence = any(bool(re.search(pattern, sequence)) for sequence in hypernet_sequences)
        abba_in_address = any([a != b for a, b in re.findall(pattern, address)])
        total += not abba_in_hypernet_sequence and abba_in_address
    return total


@parse_input(str.split)
def part2(addresses):
    total = 0
    for address in addresses:
        hypernet_sequences = re.findall(r"\[[a-z]+\]", address)
        pattern = r"(?=([a-z])([a-z])\1)"
        bab = []
        rest_ip = address
        for sequence in hypernet_sequences:
            rest_ip = rest_ip.replace(sequence, "")
            bab += [(b, a) for b, a in re.findall(pattern, sequence) if b != a]
        aba = [(a, b) for a, b in re.findall(pattern, rest_ip) if a != b]
        total += any([(b, a) in bab for a, b in aba])
    return total


class Tests201607(unittest.TestCase):
    def test_part1(self):
        inputs = "abba[mnop]qrst\nabcd[bddb]xyy\naaaa[qwer]tyui\nioxxoj[asdfgh]zxcvbn"
        expected = 2
        self.assertEqual(expected, part1(inputs))

    def test_part2(self):
        inputs = "aba[bab]xyz\nxyx[xyx]xyx\naaa[kek]eke\nzazbz[bzb]cdb"
        expected = 3
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
