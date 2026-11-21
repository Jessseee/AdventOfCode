# Day 04 of Advent of Code 2021
# Giant Squid

# We found ourselves a squid friend, and they want to play bingo!
# Bingo is played on a set of boards each consisting of a 5x5 grid of numbers.
# Numbers are chosen at random, and the chosen number is marked on all boards on
# which it appears. If all numbers in any row or any column of a board are marked,
# that board wins. (Diagonals don't count.) The submarine's bingo subsystem has
# given us a series of random numbers and bingo cards.

# It is our job to find out when which bingo card will win.
# We can either give the giant squid the first winning card or the last.
# depending on if we want to make friend.


import re
import unittest

from aoc.helpers import import_input


def solve(inputs):
    scores = []
    inputs = inputs.split("\n\n")
    numbers = [int(num) for num in inputs[0].split(",")]
    boards = [[[int(num) for num in re.findall(".. ?", line)] for line in board.split("\n")] for board in inputs[1:]]

    for num in numbers:
        completed = []
        for board in boards:
            for row in board:
                if num in row:
                    # mark the number by setting the value to False.
                    row[row.index(num)] = False
            # Check if any row or column do not have any 'truthy' values.
            if any([not any(row) for row in board]) or any([not any(col) for col in list(zip(*board))]):
                scores.append(sum(sum(board, [])) * num)
                completed.append(board)
        for board in completed:
            boards.remove(board)
    return scores


def part1(inputs):
    return solve(inputs)[0]


def part2(inputs):
    return solve(inputs)[-1]


class Tests202104(unittest.TestCase):
    def test_preserves_existing_results(self):
        inputs = "1,2,3,4\n\n 1  2\n 3  4\n\n 1  3\n 2  4"
        expected = [14, 14]
        self.assertEqual(expected, solve(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
