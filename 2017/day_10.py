# Day 10 of Advent of Code 2017
# Knot Hash
import unittest
from functools import reduce
from operator import mul, xor

from aoc.helpers import import_input, parse_input


class KnotHash:
    def __init__(self, inputs, salt=None, rounds=64, length=256, blocks=16):
        self.list = list(range(0, length))
        self.length = length
        self.blocks = blocks
        self.skip = 0
        self.start = 0

        if length % blocks != 0:
            raise Exception(f"{length} is not dividable into {blocks} blocks.")

        if salt:
            inputs += salt

        for _ in range(rounds):
            self.run(inputs)

    def run(self, inputs):
        for char in inputs:
            self.list[:char] = reversed(self.list[:char])
            roll = (char + self.skip) % self.length
            self.list = self.list[roll:] + self.list[:roll]
            self.start += char + self.skip
            self.skip += 1

    def sparse_hash(self):
        values = self.list.copy()
        roll = self.start % self.length
        if roll > 0:
            values = values[-roll:] + values[: self.length - roll]
        return values

    def dense_hash(self):
        dense_hash = []
        sparse_hash = self.sparse_hash()
        for i in range(self.blocks):
            num_elements = self.length // self.blocks
            offset = i * num_elements
            elements = sparse_hash[offset : offset + num_elements]
            dense_hash.append(reduce(xor, elements))
        return "".join(map(lambda i: f"{i:x}", dense_hash))


def parser(inputs):
    return list(map(int, inputs.split(",")))


@parse_input(parser)
def part1(inputs):
    knot_hash = KnotHash(inputs, rounds=1)
    return reduce(mul, knot_hash.sparse_hash()[:2])


@parse_input(lambda x: list(map(ord, x)))
def part2(inputs):
    salt = [17, 31, 73, 47, 23]
    knot_hash = KnotHash(inputs, salt)
    return knot_hash.dense_hash()


class Tests201710(unittest.TestCase):
    def test_knot_hash(self):
        inputs = "3,4,1,5"
        self.assertEqual([3, 4, 2, 1, 0], KnotHash(parser(inputs), rounds=1, length=5, blocks=1).sparse_hash())

    def test_existing_hash_format(self):
        # Preserve the existing unpadded hexadecimal output.
        inputs = "AoC 2017"
        expected = "33efeb34ea91902bb2f59c9920caa6cd"
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
