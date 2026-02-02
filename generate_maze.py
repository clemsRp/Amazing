#!/usr/bin/env python3

import random
import copy
from solve_maze import get_shortest_path


class MazeGenerator:
    '''
    Class for the maze generation
    '''

    def __init__(self, configs: dict) -> None:
        '''
        Init of the maze varaibles
        '''
        self.configs = configs
        self.maze = []
        self.first_maze = []

    def get_first_maze(self) -> list:
        '''
        Return the first maze generated
        before the perfect modifications
        '''
        return self.first_maze

    def get_order(self, coor: tuple) -> list:
        '''
        Return a random order to chose the nodes
        '''
        nodes = []
        width, height = self.configs["WIDTH"], self.configs["HEIGHT"]
        for add_x in [-1, 1]:
            if coor[0] + add_x >= 0 and coor[0] + add_x < width:
                nodes.append((coor[0] + add_x, coor[1]))

        for add_y in [-1, 1]:
            if coor[1] + add_y >= 0 and coor[1] + add_y < height:
                nodes.append((coor[0], coor[1] + add_y))

        random.shuffle(nodes)
        return nodes

    def break_wall(
                self, maze: list, current: tuple, next: tuple
            ) -> None:
        '''
        Break the common wall between 2 cells
        '''
        start_val = maze[current[1]][current[0]]
        end_val = maze[next[1]][next[0]]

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
        self, maze: list, current: tuple, next_cell: tuple
    ) -> bool:
        '''
        Check if a wall exists between current and next_cell
        '''
        val = int(maze[current[1]][current[0]], 16)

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

    def add_extra_passages(self, maze: list, not_visited: list) -> None:
        '''
        Add extra passages to create a non-perfect maze (with loops)
        '''
        width = self.configs["WIDTH"]
        height = self.configs["HEIGHT"]

        # Add extra walls (about 5% of total cells)
        extra_walls = (width * height) * 0.05
        if extra_walls < 1:
            extra_walls = 1

        attempts = 0
        added = 0
        max_attempts = extra_walls * 10

        while added < extra_walls and attempts < max_attempts:
            attempts += 1

            # Random cell
            x = random.randint(0, width - 1)
            y = random.randint(0, height - 1)
            current = (x, y)

            # Get valid neighbors
            neighbors = []
            for add_x in [-1, 1]:
                nx = x + add_x
                if 0 <= nx < width:
                    neighbors.append((nx, y))
            for add_y in [-1, 1]:
                ny = y + add_y
                if 0 <= ny < height:
                    neighbors.append((x, ny))

            neighbors = [n for n in neighbors if n in not_visited]

            if not neighbors:
                continue

            next_cell = random.choice(neighbors)

            # Only remove if wall exists
            if self.wall_exists(maze, current, next_cell):
                self.break_wall(maze, current, next_cell)
                added += 1

        print(f"Added {added} extra passages for non-perfect maze")

    def algo_dfs(self, maze: list, not_visited: list, start: tuple) -> None:
        '''
        Bonus algorithme that generate the maze
        '''
        stack = [start]
        not_visited = set(not_visited)

        not_visited.remove(start)

        while stack:
            current = stack[-1]
            neighbors = [
                    n for n in self.get_order(current) if n in not_visited
                ]

            if neighbors:
                next_cell = random.choice(neighbors)

                self.break_wall(maze, current, next_cell)
                stack.append(next_cell)
                not_visited.remove(next_cell)
            else:
                stack.pop()

    def algo_prim(self, maze: list, not_visited: list, start: tuple) -> None:
        '''
        Prim's Algorithm for maze generation.
        '''
        in_maze = {start}
        not_visited_set = set(not_visited)
        not_visited_set.discard(start)

        # Frontier: walls/edges that could be opened
        frontier: list = []

        # Add initial frontiers from start cell
        for neighbor in self.get_order(start):
            if neighbor in not_visited_set:
                frontier.append((start, neighbor))

        while frontier and not_visited_set:
            # Pick a random frontier edge
            idx = random.randint(0, len(frontier) - 1)
            current, next_cell = frontier.pop(idx)

            # Skip if next_cell is already in maze
            if next_cell not in not_visited_set:
                continue

            # Remove wall and add next_cell to maze
            self.break_wall(maze, current, next_cell)
            in_maze.add(next_cell)
            not_visited_set.remove(next_cell)

            # Add new frontier edges from next_cell
            for neighbor in self.get_order(next_cell):
                if neighbor in not_visited_set:
                    frontier.append((next_cell, neighbor))

    def algo_kruskal(
        self, maze: list, not_visited: list, start: tuple
    ) -> None:
        '''
        Kruskal's Algorithm for maze generation using Union-Find.
        '''
        cells = set(not_visited)

        # Union-Find data structure
        parent: dict = {cell: cell for cell in cells}
        rank: dict = {cell: 0 for cell in cells}

        def find(cell: tuple) -> tuple:
            '''
            Find root of the set containing cell (with path compression)
            '''
            if parent[cell] != cell:
                parent[cell] = find(parent[cell])
            return parent[cell]

        def union(current: tuple, next_cell: tuple) -> bool:
            '''
            Union two sets. Returns True if they were in different sets.
            '''
            root1 = find(current)
            root2 = find(next_cell)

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
        width = self.configs["WIDTH"]
        height = self.configs["HEIGHT"]

        for x in range(width):
            for y in range(height):
                cell = (x, y)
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
                self.break_wall(maze, current, next_cell)

    def set_pattern(self, width: int, height: int, not_visited: list) -> list:
        '''
        Remove the 42 pattern's nodes in order to draw the pattern
        '''
        start_x, start_y = (width - 7) // 2, (height - 5) // 2
        list_pattern = [
            (start_x, start_y),
            (start_x, start_y + 1),
            (start_x, start_y + 2),
            (start_x + 1, start_y + 2),
            (start_x + 2, start_y + 2),
            (start_x + 2, start_y + 3),
            (start_x + 2, start_y + 4),
            (start_x + 4, start_y),
            (start_x + 5, start_y),
            (start_x + 6, start_y),
            (start_x + 6, start_y + 1),
            (start_x + 6, start_y + 2),
            (start_x + 5, start_y + 2),
            (start_x + 4, start_y + 2),
            (start_x + 4, start_y + 3),
            (start_x + 4, start_y + 4),
            (start_x + 5, start_y + 4),
            (start_x + 6, start_y + 4),
        ]
        for elem in list_pattern:
            if elem in not_visited:
                not_visited.remove(elem)

        return list_pattern

    def is_neighbour(self, cell1: tuple, cell2: tuple) -> bool:
        '''
        Return True if cell1 and cell2 are neighbours
        '''
        possibilities = [
            [0, 1], [1, 0], [0, -1], [-1, 0]
        ]
        for pos in possibilities:
            if cell1[0] == cell2[0] + pos[0] and cell1[1] == cell2[1] + pos[1]:
                return True

        return False

    def get_shortcuts(self, maze: list) -> list:
        '''
        Return a list of a duo of nodes that are in the path
        but not consecutives in the path order
        '''
        path = get_shortest_path(self.configs, maze)[1]

        i = 0
        res = []

        while i < len(path):
            current = path[i]
            for node in path:
                cond1 = i >= 0 and node != path[i - 1]
                cond2 = i < len(path) - 1 and node != path[i + 1]
                conds = cond1 and cond2
                if self.is_neighbour(current, node) and conds:
                    res.append((current, node))
            i += 1

        res.sort(
            key=lambda cells: abs(path.index(cells[0]) - path.index(cells[1])),
            reverse=True
        )
        return res[:5]

    def generate_maze(self) -> list | None:
        '''
        Return the generated maze
        '''
        if self.configs is None:
            return None

        self.maze = [
            ["F" for _ in range(self.configs["WIDTH"])]
            for _ in range(self.configs["HEIGHT"])
        ]

        # Init of the not_visited node list
        not_visited = []
        for x in range(self.configs["WIDTH"]):
            for y in range(self.configs["HEIGHT"]):
                not_visited.append((x, y))

        # Set the 42 pattern if possible
        if self.configs["WIDTH"] < 9 or self.configs["HEIGHT"] < 7:
            print("Maze too small to include 42 pattern")
        else:
            self.set_pattern(
                    self.configs["WIDTH"], self.configs["HEIGHT"],
                    not_visited
                )

        # Set the seed if needed
        if "SEED" in self.configs and self.configs["SEED"] is not None:
            random.seed(self.configs['SEED'])

        # === Algorithm Dispatcher ===
        algorithm = self.configs.get("ALGORITHM", "dfs").lower()

        if algorithm == "prim":
            print("Using Prim's Algorithm")
            self.algo_prim(self.maze, not_visited, (0, 0))
        elif algorithm == "kruskal":
            print("Using Kruskal's Algorithm")
            self.algo_kruskal(self.maze, not_visited, (0, 0))
        else:
            print("Using DFS with Backtracking")
            self.algo_dfs(self.maze, not_visited, (0, 0))

        # Set the first maze as the maze configuration
        # before doing the perfect modifications
        self.first_maze = copy.deepcopy(self.maze)

        # if not self.configs["PERFECT"]:
        #     nodes = self.get_shortcuts(self.maze)
        #     for (cell1, cell2) in nodes:
        #         self.break_wall(self.maze, cell1, cell2)

        # Does the perfect modification if needed
        if not self.configs["PERFECT"]:
            nodes = self.get_shortcuts(self.maze)
            for (cell1, cell2) in nodes:
                self.add_extra_passages(self.maze, not_visited)

        return self.maze
