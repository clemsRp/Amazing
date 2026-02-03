#!/usr/bin/env python3

import random
import copy

from mazegen.solve_maze import get_shortest_path

from mazegen.algo_dfs import algo_dfs
from mazegen.algo_prim import algo_prim
from mazegen.algo_kruskal import algo_kruskal

from mazegen.algo_utils import break_wall
from mazegen.make_perfect import get_shortcuts, add_extra_passages


class MazeGenerator:
    '''
    Class for the maze generation
    '''

    def __init__(self, configs: dict) -> None:
        '''
        Init of the maze varaibles
        '''
        if "WIDTH" not in configs:
            raise Exception("'WIDTH' key is missing")
        if "HEIGHT" not in configs:
            raise Exception("'HEIGHT' key is missing")
        if "ENTRY" not in configs:
            raise Exception("'ENTRY' key is missing")
        if "EXIT" not in configs:
            raise Exception("'EXIT' key is missing")
        if "OUTPUT_FILE" not in configs:
            raise Exception("'OUTPUT_FILE' key is missing")
        if "PERFECT" not in configs:
            raise Exception("'PERFECT' key is missing")

        # Verify that the configs are valid
        if configs["ENTRY"][0] < 0 or configs["ENTRY"][1] < 0:
            raise Exception("Entry coordinates must be positives")
        if configs["EXIT"][0] < 0 or configs["EXIT"][1] < 0:
            raise Exception("Exit coordinates must be positives")
        if configs["ENTRY"][0] >= configs["WIDTH"]:
            raise Exception("Entry coordinates are not "
                            "inside the maze limits")
        if configs["EXIT"][0] >= configs["WIDTH"]:
            raise Exception("Exit coordinates are not "
                            "inside the maze limits")
        if configs["ENTRY"][1] >= configs["HEIGHT"]:
            raise Exception("Entry coordinates are not "
                            "inside the maze limits")
        if configs["EXIT"][1] >= configs["HEIGHT"]:
            raise Exception("Exit coordinates are not "
                            "inside the maze limits")
        if configs["ENTRY"] == configs["EXIT"]:
            raise Exception("Entry and exit must be different")

        self.configs: dict = configs
        self.maze: list = []
        self.first_maze: list = []

    def get_first_maze(self) -> list:
        '''
        Return the first maze generated
        before the perfect modifications
        '''
        return self.first_maze

    def set_pattern(self, width: int, height: int, not_visited: list) -> list:
        '''
        Remove the 42 pattern's nodes in order to draw the pattern
        '''
        start_x: int
        start_y: int
        start_x, start_y = (width - 7) // 2, (height - 5) // 2
        self.list_pattern = [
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
        for elem in self.list_pattern:
            if elem in not_visited:
                not_visited.remove(elem)

        return self.list_pattern

    def init_maze(self) -> None:
        '''
        Initialize the maze
        '''
        self.maze = [
            ["F" for _ in range(self.configs["WIDTH"])]
            for _ in range(self.configs["HEIGHT"])
        ]

        # Init of the not_visited node list
        self.not_visited: list = []
        for x in range(self.configs["WIDTH"]):
            for y in range(self.configs["HEIGHT"]):
                self.not_visited.append((x, y))

        # Set the 42 pattern if possible
        if self.configs["WIDTH"] < 9 or self.configs["HEIGHT"] < 7:
            print("Maze too small to include 42 pattern")
        else:
            self.set_pattern(
                    self.configs["WIDTH"], self.configs["HEIGHT"],
                    self.not_visited
                )

    def generate_maze(self) -> list | None:
        '''
        Return the generated maze
        '''
        if self.configs is None:
            return None

        self.init_maze()

        # Set the seed if needed
        if "SEED" in self.configs and self.configs["SEED"] is not None:
            random.seed(self.configs['SEED'])

        # === Algorithm Dispatcher ===
        algorithm: str = self.configs.get("ALGORITHM", "dfs").lower()

        if algorithm == "prim":
            algo_prim(self.configs, self.maze, self.not_visited, (0, 0))

        elif algorithm == "kruskal":
            algo_kruskal(self.configs, self.maze, self.not_visited, (0, 0))

        else:
            algo_dfs(self.configs, self.maze, self.not_visited, (0, 0))

        # Set the first maze as the maze configuration
        # before doing the perfect modifications
        self.first_maze = copy.deepcopy(self.maze)

        # Does the perfect modification if needed
        if not self.configs["PERFECT"]:
            if algorithm == "dfs":
                nodes: list = get_shortcuts(
                        self.configs, self.maze, get_shortest_path
                    )
                for (cell1, cell2) in nodes:
                    break_wall(self.maze, cell1, cell2)
            else:
                add_extra_passages(self.configs, self.maze, self.list_pattern)

        return self.maze
