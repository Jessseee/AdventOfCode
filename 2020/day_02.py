# Day 02 of Advent of Code 2020
# Toboggan Corporation password policy checker
import unittest

from aoc.helpers import import_input, parse_input


# Part one
def sled_rental_pswd_policy_checker(lines):
    """
    Print the number of valid passwords according to the sled rental password policy
    """
    nr_of_valid_passwords = 0
    for line in lines:
        min_char, max_char, char, password = dissect_line(line)
        if max_char >= password.count(char) >= min_char:
            nr_of_valid_passwords += 1
    return nr_of_valid_passwords


# Part two
def toboggan_corp_pswd_policy_checker(lines):
    """
    Print the number of valid passwords according to Toboggan Corporation's password policy
    """
    nr_of_valid_passwords = 0
    for line in lines:
        first_char, second_char, char, password = dissect_line(line)
        if (password[first_char] == char) is not (password[second_char] == char):
            nr_of_valid_passwords += 1
    return nr_of_valid_passwords


def dissect_line(line):
    """
    :param str line: The line to be dissected
    :returns: The dissected policy and password
    """
    policy, password = line.split(":")
    limits, char = policy.split(" ")
    first_limit, second_limit = map(int, limits.split("-"))
    return first_limit, second_limit, char, password


@parse_input(lambda x: x.splitlines(keepends=True))
def part1(lines):
    return sled_rental_pswd_policy_checker(lines)


@parse_input(lambda x: x.splitlines(keepends=True))
def part2(lines):
    return toboggan_corp_pswd_policy_checker(lines)


class Tests202002(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(2, part1("1-3 a: abcde\n1-3 b: cdefg\n2-9 c: ccccccccc"))

    def test_part2(self):
        self.assertEqual(1, part2("1-3 a: abcde\n1-3 b: cdefg\n2-9 c: ccccccccc"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
