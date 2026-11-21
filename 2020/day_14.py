# Day 14 of Advent of Code 2020
# Fixing the sea port computer
import unittest

from aoc.helpers import import_input, parse_input


def apply_bitmask_v1(value, bitmask):
    bin_value = format(value, f"0{MASK_LEN}b")
    for i in range(MASK_LEN):
        if bitmask[i] == "X":
            continue
        else:
            replace_chr(i, bitmask[i], bin_value)
    return int(bin_value, 2)


def run_init_program_v1(instructions):
    mem = [0] * max([int(value) for key, value in instructions if key[:3] == "mem"])
    cur_mask = "X" * MASK_LEN
    for instruction, value in instructions:
        if instruction == "mask":
            print(f"changed mask to [{value}]")
            cur_mask = value
        elif instruction[:3] == "mem":
            masked_value = apply_bitmask_v1(int(value), cur_mask)
            mem_adr = int(instruction[4:-1])
            mem[mem_adr] = masked_value
            print(f"mem[{mem_adr}] = {masked_value}")
    return mem


def apply_bitmask_v2(address, bitmask):
    bin_adr = format(address, f"0{MASK_LEN}b")
    floating = []
    addresses = []
    for i in range(MASK_LEN):
        if bitmask[i] == "0":
            continue
        if bitmask[i] == "1":
            bin_adr = replace_chr(i, "1", bin_adr)
        if bitmask[i] == "X":
            floating.append(i)
    for i in range(2 ** len(floating)):
        address = bin_adr
        for index in floating:
            address = replace_chr(index, str(i % 2), address)
            i = i // 2
        addresses.append(int(address, 2))
    return addresses


def run_init_program_v2(instructions):
    mem = dict()
    cur_mask = "0" * 36
    for instruction, value in instructions:
        if instruction == "mask":
            print(f"changed mask to [{value}]")
            cur_mask = value
        elif instruction[:3] == "mem":
            mem_adrs = apply_bitmask_v2(int(instruction[4:-1]), cur_mask)
            for mem_adr in mem_adrs:
                mem[mem_adr] = int(value)
                print(f"mem[{mem_adr}] = {value}")
    return mem.values()


MASK_LEN = 36


def replace_chr(i, char, string):
    return string[:i] + char + string[i + 1 :]


def parser(inputs):
    return [[key, value] for key, value in [key_value.split(" = ") for key_value in inputs.split("\n")]]


@parse_input(parser)
def part1(instructions):
    return sum(run_init_program_v1(instructions))


@parse_input(parser)
def part2(instructions):
    return sum(run_init_program_v2(instructions))


class Tests202014(unittest.TestCase):
    def test_part2(self):
        self.assertEqual(
            208,
            part2(
                "mask = 000000000000000000000000000000X1001X\nmem[42] = 100\nmask = 00000000000000000000000000000000X0XX\nmem[26] = 1"
            ),
        )


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
