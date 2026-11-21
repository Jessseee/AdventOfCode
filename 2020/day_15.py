# Day 15 of Advent of Code 2020
# Memory games
import unittest

from aoc.helpers import import_input, parse_input


def play_memory_game(start_numbers, number_of_turns):
    previous = {number: i + 1 for i, number in enumerate(start_numbers)}
    turn = len(previous)
    number = int(start_numbers[-1])
    while turn < number_of_turns:
        if not previous.get(number, None):
            previous[number] = turn
            number = 0
        else:
            last_seen = previous[number]
            previous[number] = turn
            number = turn - last_seen
        turn += 1
    return number


@parse_input(lambda x: list(map(int, x.split(","))))
def part1(start_numbers):
    return play_memory_game(start_numbers, 2020)


@parse_input(lambda x: list(map(int, x.split(","))))
def part2(start_numbers):
    return play_memory_game(start_numbers, 30000000)


class Tests202015(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(436, part1("0,3,6"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
