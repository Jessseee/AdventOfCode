# Day 21 of Advent of Code 2020
# I might be allergic to that
import re
import unittest

from aoc.helpers import import_input, parse_input


@parse_input(lambda x: x.split("\n"))
def solve(menu):
    allergens_dict = {}
    no_allergens = set()
    foods = {
        tuple(ingredients.split(" ")): allergens.split(", ")
        for ingredients, allergens in [re.search(r"(.*) \(contains (.*)\)$", food).groups() for food in menu]
    }

    for ingredients, allergens in foods.items():
        for allergen in allergens:
            if allergen in allergens_dict:
                allergens_dict[allergen] = allergens_dict.get(allergen).intersection(ingredients)
            else:
                allergens_dict[allergen] = set(ingredients)

    count = 0
    for ingredients in foods:
        for ingredient in ingredients:
            if ingredient not in sorted({x for v in allergens_dict.values() for x in v}):
                no_allergens.add(ingredient)
                count += 1

    taken = []
    for key in sorted(allergens_dict, key=lambda key: len(allergens_dict[key])):
        for ingredient in taken:
            if ingredient in allergens_dict[key]:
                allergens_dict[key].remove(ingredient)
        for ingredient in allergens_dict[key]:
            taken.append(ingredient)
    return count, allergens_dict


def part1(inputs):
    return solve(inputs)[0]


def part2(inputs):
    return solve(inputs)[1]


class Tests202021(unittest.TestCase):
    def test_preserves_existing_results(self):
        inputs = "mxmxvkd kfcds sqjhc nhms (contains dairy, fish)\ntrh fvjkl sbzzf mxmxvkd (contains dairy)\nsqjhc fvjkl (contains soy)\nsqjhc mxmxvkd sbzzf (contains fish)"
        expected = (5, {"dairy": {"mxmxvkd"}, "fish": {"sqjhc"}, "soy": {"fvjkl"}})
        self.assertEqual(expected, (part1(inputs), part2(inputs)))


if __name__ == "__main__":
    inputs = import_input()
    print("part 1:", part1(inputs))
    print("part 2:", part2(inputs))
