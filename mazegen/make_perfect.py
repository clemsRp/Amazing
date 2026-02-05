#!/usr/bin/env python3

import random
from typing import Callable, Dict, List, Any, Tuple
from mazegen.algo_utils import break_wall, wall_exists


def is_neighbour(cell1: tuple, cell2: tuple) -> bool:
    '''
    Return True if cell1 and cell2 are neighbours
    '''
    possibilities: list = [
        [0, 1], [1, 0], [0, -1], [-1, 0]
    ]
    for pos in possibilities:
        if cell1[0] == cell2[0] + pos[0] and cell1[1] == cell2[1] + pos[1]:
            return True

    return False


def get_shortcuts(
            configs: dict, maze: list,
            get_shortest_path: Callable[
                [Dict[str, Any], List[List[str]]],
                Tuple[str, List[Tuple[int, int]]],
            ]
        ) -> list:
    '''
    Return a list of a duo of nodes that are in the path
    but not consecutives in the path order
    '''
    path: list = get_shortest_path(configs, maze)[1]

    i: int = 0
    res: list = []

    for i in range(len(path)):
        current: tuple = path[i]
        for node in path:
            cond1: bool = i >= 0 and node != path[i - 1]
            cond2: bool = i < len(path) - 1 and node != path[i + 1]
            conds: bool = cond1 and cond2
            if is_neighbour(current, node) and conds:
                res.append((current, node))

    res.sort(
        key=lambda cells: abs(path.index(cells[0]) - path.index(cells[1])),
        reverse=True
    )
    return res[:5]


def add_extra_passages(configs: dict, maze: list, list_pattern: list) -> None:
    '''
    Add extra passages to create a non-perfect maze (with loops)
    '''
    width: int = configs["WIDTH"]
    height: int = configs["HEIGHT"]

    # Add extra walls (about 3% of total cells)
    extra_walls: int = int((width * height) * 0.03)
    if extra_walls < 1:
        extra_walls = 1

    added: int = 0

    while added < extra_walls:
        # Random cell
        x: int = random.randint(0, width - 1)
        y: int = random.randint(0, height - 1)
        while (x, y) in list_pattern:
            x = random.randint(0, width - 1)
            y = random.randint(0, height - 1)
        current = (x, y)

        # Get valid neighbors
        neighbors: list = []
        for add_x in [-1, 1]:
            nx: int = x + add_x
            if 0 <= nx < width and (nx, y) not in list_pattern:
                neighbors.append((nx, y))
        for add_y in [-1, 1]:
            ny: int = y + add_y
            if 0 <= ny < height and (x, ny) not in list_pattern:
                neighbors.append((x, ny))

        if not neighbors:
            continue

        next_cell: tuple = random.choice(neighbors)

        # Only remove if wall exists
        if wall_exists(maze, current, next_cell):
            break_wall(maze, current, next_cell)
            added += 1
