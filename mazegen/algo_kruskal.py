#!/usr/bin/env python3

import random
from typing import Set
from mazegen.algo_utils import break_wall


def algo_kruskal(
            configs: dict, maze: list, not_visited: list, start: tuple
        ) -> None:
    '''
    Kruskal's Algorithm for maze generation using Union-Find.
    '''
    cells: Set[tuple] = set(not_visited)

    # Union-Find data structure
    parent: dict = {cell: cell for cell in cells}
    rank: dict = {cell: 0 for cell in cells}

    def find(cell: tuple) -> tuple:
        '''
        Find root of the set containing cell (with path compression)
        '''
        c: tuple = parent[cell]
        if c != cell:
            c = find(c)
        return c

    def union(current: tuple, next_cell: tuple) -> bool:
        '''
        Union two sets. Returns True if they were in different sets.
        '''
        root1: tuple = find(current)
        root2: tuple = find(next_cell)

        if root1 == root2:
            return False  # Already in same set

        # Union by rank
        if rank[root1] < rank[root2]:
            parent[root1] = root2
        elif rank[root1] > rank[root2]:
            parent[root2] = root1
        else:
            parent[root2] = root1
            rank[root1] += 1

        return True

    # Create list of all possible edges (walls between adjacent cells)
    edges: list = []
    width: int = configs["WIDTH"]
    height: int = configs["HEIGHT"]

    for x in range(width):
        for y in range(height):
            cell: tuple = (x, y)
            if cell not in cells:
                continue
            # Add edge to East neighbor
            if x + 1 < width and (x + 1, y) in cells:
                edges.append((cell, (x + 1, y)))
            # Add edge to South neighbor
            if y + 1 < height and (x, y + 1) in cells:
                edges.append((cell, (x, y + 1)))

    # Shuffle edges for randomness
    random.shuffle(edges)

    # Process edges
    for current, next_cell in edges:
        if union(current, next_cell):
            break_wall(maze, current, next_cell)
