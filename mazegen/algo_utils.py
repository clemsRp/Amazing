#!/usr/bin/env python3

import random


def get_order(configs: dict, coor: tuple) -> list:
    '''
    Return a random order to chose the nodes
    '''
    nodes: list = []
    width: int
    height: int
    width, height = configs["WIDTH"], configs["HEIGHT"]
    for add_x in [-1, 1]:
        if coor[0] + add_x >= 0 and coor[0] + add_x < width:
            nodes.append((coor[0] + add_x, coor[1]))

    for add_y in [-1, 1]:
        if coor[1] + add_y >= 0 and coor[1] + add_y < height:
            nodes.append((coor[0], coor[1] + add_y))

    random.shuffle(nodes)
    return nodes


def break_wall(
            maze: list, current: tuple, next: tuple
        ) -> None:
    '''
    Break the common wall between 2 cells
    '''
    start_val: str = maze[current[1]][current[0]]
    end_val: str = maze[next[1]][next[0]]

    if current[0] == next[0]:
        if current[1] + 1 == next[1]:
            start_val = hex(int(start_val, 16) & ~4)[2:].upper()
            end_val = hex(int(end_val, 16) & ~1)[2:].upper()
        elif current[1] - 1 == next[1]:
            start_val = hex(int(start_val, 16) & ~1)[2:].upper()
            end_val = hex(int(end_val, 16) & ~4)[2:].upper()
    elif current[1] == next[1]:
        if current[0] + 1 == next[0]:
            start_val = hex(int(start_val, 16) & ~2)[2:].upper()
            end_val = hex(int(end_val, 16) & ~8)[2:].upper()
        elif current[0] - 1 == next[0]:
            start_val = hex(int(start_val, 16) & ~8)[2:].upper()
            end_val = hex(int(end_val, 16) & ~2)[2:].upper()

    maze[current[1]][current[0]] = start_val
    maze[next[1]][next[0]] = end_val


def wall_exists(
            maze: list, current: tuple, next_cell: tuple
        ) -> bool:
    '''
    Check if a wall exists between current and next_cell
    '''
    val: int = int(maze[current[1]][current[0]], 16)

    if current[0] == next_cell[0]:
        if current[1] + 1 == next_cell[1]:
            return (val & 4) != 0  # South wall
        elif current[1] - 1 == next_cell[1]:
            return (val & 1) != 0  # North wall
    elif current[1] == next_cell[1]:
        if current[0] + 1 == next_cell[0]:
            return (val & 2) != 0  # East wall
        elif current[0] - 1 == next_cell[0]:
            return (val & 8) != 0  # West wall

    return False
