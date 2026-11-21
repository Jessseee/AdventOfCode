# Day 07 of Advent of Code 2020
# Where to put my shiny golden bag
import re
import unittest

from aoc.helpers import import_input, parse_input

searched_bag = "shiny gold"


def parser(inputs):
    luggage_rules = re.sub("bags?", "", inputs).replace(".", "").split("\n")
    luggage_rules = [rule.split("contain") for rule in luggage_rules]
    return {rule[0].strip(): [bag.strip() for bag in rule[1].split(",")] for rule in luggage_rules}


@parse_input(parser)
def part2(luggage_rules):
    def contains(inner_bag):
        count = 0
        containing_bags = [rule[0] for rule in luggage_rules.items() if inner_bag in rule[1]]
        if containing_bags:
            print(inner_bag)
            print(containing_bags)
            for bag in containing_bags:
                count += contains(bag)
        else:
            return count

    def contained_in(outer_bag, count=0):
        contained_bags = luggage_rules[outer_bag]
        if not contained_bags:
            return count
        print(outer_bag)
        print(contained_bags)
        print(count)
        for bag in contained_bags:
            if bag != "no other":
                count += int(bag[:1]) * contained_in(bag[2:], count)
        return count

    return contained_in(searched_bag)


class Tests202007(unittest.TestCase):
    def test_preserves_existing_results(self):
        inputs = "shiny gold bags contain no other bags."
        expected = 0
        self.assertEqual(expected, part2(inputs))


if __name__ == "__main__":
    inputs = import_input()
    print("part 2:", part2(inputs))
