# Day 04 of Advent of Code 2023
# Scratchcards

# The gondola ride brings us to a new sky-island named Island Island
# (because it is a floating island with islands). Here we meet another Elf
# who runs the Gondola station. They apparently received a bunch of scratchcards
# as a gift, but have no idea how to find out what they won. Our task is to find
# out how to score the scratchcards, so the Elf can go collect their price.

import re
import unittest

from aoc.helpers import import_input, parse_input


def parse_card(card):
    numbers = card.split(":")[1].split("|")
    return [tuple(int(n) for n in re.findall(r"\d+", line)) for line in numbers]


def count_cards(key, card_dict, acc=1):
    for other_key in card_dict[key]:
        acc += count_cards(other_key, card_dict)
    return acc


@parse_input(lambda x: list(map(parse_card, x.split("\n"))))
def solve(inputs):
    score, cards = 0, {}
    for i, (numbers, winning) in enumerate(inputs, start=1):
        matches = [number for number in numbers if number in winning]
        score += 2 ** (len(matches) - 1) if len(matches) > 0 else 0
        cards[i] = list(range(i + 1, i + 1 + len(matches)))

    total_nr_cards = 0
    for key in cards.keys():
        total_nr_cards += count_cards(key, cards)
    return score, total_nr_cards


def part1(inputs):
    return solve(inputs)[0]


def part2(inputs):
    return solve(inputs)[1]


class Tests202304(unittest.TestCase):
    def test_part1(self):
        self.assertEqual(1, part1("Card 1: 1 2 | 2 3\nCard 2: 1 | 3"))

    def test_part2(self):
        self.assertEqual(3, part2("Card 1: 1 2 | 2 3\nCard 2: 1 | 3"))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
