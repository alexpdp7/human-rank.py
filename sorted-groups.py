#!/usr/bin/env python3
"""
Rank a list of elements in groups of equal value.

The program iterates over the list of elements and asks you to place the element in an existing group, or slot it at the beginning, end, or two existing groups.
"""
import argparse
import logging
import os
import pathlib
import random


class Ranking:
    def __init__(self, elements):
        self.to_sort = list(elements)
        random.shuffle(self.to_sort)

    def rank(self):
        self.sorted_groups = []
        while self.to_sort:
            element = self.to_sort.pop()
            self.place(element)

    def place(self, element):
        print("-" * os.environ.get("COLUMNS", 10))
        print(f"placing {element}")
        pos = 0
        print(pos)
        for sorted_group in self.sorted_groups:
            pos += 1
            print(pos, sorted_group)
            pos += 1
            print(pos)
        i = input(">>> ")
        i = int(i)
        match i:
            case 0:
                self.sorted_groups = [set([element])] + self.sorted_groups
            case _ if i % 2 == 1:
                logging.debug("adding to group %s, %s", i//2, self.sorted_groups[i//2])
                self.sorted_groups[i//2].add(element)
            case _:
                after = i // 2
                logging.debug("slotting in %s", after)
                self.sorted_groups = self.sorted_groups[:after] + [set([element])] + self.sorted_groups[after:]

    def state_as_str(self):
        state = f"elements to sort ({len(self.to_sort)}):\n"
        state += "\n".join(self.to_sort)
        state += "\n"
        state += "sorted groups:\n"
        for i, sorted_group in enumerate(self.sorted_groups):
             for element in sorted_group:
                 state += f"{i + 1} {element}\n"
        return state

def main():
    parser = argparse.ArgumentParser(description=__doc__.strip())
    parser.add_argument("elements", type=pathlib.Path)
    parser.add_argument("--debug", action="store_true")
    args = parser.parse_args()

    if args.debug:
        logging.basicConfig(level=logging.DEBUG)

    elements = args.elements.read_text()
    elements = elements.splitlines()
    elements = map(str.strip, elements)
    elements = filter(None, elements)
    elements = list(elements)

    ranking = Ranking(elements)
    ranking.rank()
    print(ranking.state_as_str())

if __name__ == "__main__":
    main()
