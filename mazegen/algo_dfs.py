#!/usr/bin/env python3

import random
from mazegen.algo_utils import get_order, break_wall


def algo_dfs(
            configs: dict, maze: list,
            not_visited: list, start: tuple
        ) -> None:
    '''
    Bonus algorithme that generate the maze
    '''
    stack: list = [start]
    not_visited: set = set(not_visited)
    not_visited.remove(start)

    while stack:
        current: tuple = stack[-1]
        neighbors: list = [
                n for n in get_order(configs, current) if n in not_visited
            ]

        if neighbors:
            next_cell: tuple = random.choice(neighbors)
            break_wall(maze, current, next_cell)
            stack.append(next_cell)
            not_visited.remove(next_cell)

        else:
            stack.pop()
