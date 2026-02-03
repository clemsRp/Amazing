#!/usr/bin/env python3

import random
from mazegen.algo_utils import break_wall, get_order


def algo_prim(
            configs: dict, maze: list, not_visited: list, start: tuple
        ) -> None:
    '''
    Prim's Algorithm for maze generation.
    '''
    in_maze: set = {start}
    not_visited_set: set = set(not_visited)
    not_visited_set.discard(start)

    # Frontier: walls/edges that could be opened
    frontier: list = []

    # Add initial frontiers from start cell
    for neighbor in get_order(configs, start):
        if neighbor in not_visited_set:
            frontier.append((start, neighbor))

    while frontier and not_visited_set:
        # Pick a random frontier edge
        idx: int = random.randint(0, len(frontier) - 1)
        current: tuple
        next_cell: tuple
        current, next_cell = frontier.pop(idx)

        # Skip if next_cell is already in maze
        if next_cell not in not_visited_set:
            continue

        # Remove wall and add next_cell to maze
        break_wall(maze, current, next_cell)
        in_maze.add(next_cell)
        not_visited_set.remove(next_cell)

        # Add new frontier edges from next_cell
        for neighbor in get_order(configs, next_cell):
            if neighbor in not_visited_set:
                frontier.append((next_cell, neighbor))
