#!/usr/bin/env python3

import random


class MazeGenerator:
    '''
    Class for the maze generation
    '''

    def __init__(self) -> None:
        self.maze = []
        self.configs = {}

    def set_config(self, filename: str) -> dict | None:
        '''
        Return the configs if they are valid, else None
        '''
        try:
            configs = {}
            with open(filename, 'r') as f:

                # Get the configs
                content = f.read()
                content = content.split("\n")
                total = 0
                for elem in content:
                    if elem == "":
                        continue
                    if elem[0] != "#":
                        res = elem.split('=')
                        if len(res) != 2:
                            raise Exception("Line format must be KEY=VALUE")
                        key, val = res
                        configs[key] = val
                        total += 1

                if total < 6:
                    raise Exception("Invalid number of parameters")

                res = {}

                # Convert the string configs into correct types
                for (cle, val) in configs.items():
                    if cle in ["WIDTH", "HEIGHT"]:
                        res[cle] = int(val)
                    elif cle in ["ENTRY", "EXIT"]:
                        res[cle] = tuple(int(coor) for coor in val.split(","))
                        if len(res[cle]) != 2:
                            raise Exception("Invalid coordinate, \
                                must have only 2 values")
                    elif cle == "PERFECT":
                        res[cle] = val == "True"
                    elif cle == "SEED":
                        if val == "None":
                            res[cle] = None
                        else:
                            res[cle] = int(val)
                    else:
                        res[cle] = val

                # Check that mandatory keys are present
                if "WIDTH" not in res:
                    raise Exception("'WIDTH' key is missing")
                if "HEIGHT" not in res:
                    raise Exception("'HEIGHT' key is missing")
                if "ENTRY" not in res:
                    raise Exception("'ENTRY' key is missing")
                if "EXIT" not in res:
                    raise Exception("'EXIT' key is missing")
                if "OUTPUT_FILE" not in res:
                    raise Exception("'OUTPUT_FILE' key is missing")
                if "PERFECT" not in res:
                    raise Exception("'PERFECT' key is missing")

                # Verify that the configs are valid
                if res["ENTRY"][0] >= res["WIDTH"]:
                    raise Exception("Entry coordinates \
                        are not inside the maze limits")
                if res["EXIT"][0] >= res["WIDTH"]:
                    raise Exception("Exit coordinates \
                        are not inside the maze limits")
                if res["ENTRY"][1] >= res["HEIGHT"]:
                    raise Exception("Entry coordinates \
                        are not inside the maze limits")
                if res["EXIT"][1] >= res["HEIGHT"]:
                    raise Exception("Exit coordinates \
                        are not inside the maze limits")

                if res["ENTRY"] == res["EXIT"]:
                    raise Exception("Entry and exit must be different")

            return res

        except Exception as e:
            print("Error:", e)
            return None

    def get_configs(self) -> dict:
        '''
        Return the maze configs
        '''
        return self.configs

    def get_order(self, coor: tuple) -> list:
        '''
        Return the order to chose a node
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

    def algo(self, maze: list, not_visited: list, start: tuple) -> None:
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

                start_val = maze[current[1]][current[0]]
                end_val = maze[next_cell[1]][next_cell[0]]

                if current[0] == next_cell[0]:
                    if current[1] + 1 == next_cell[1]:
                        start_val = hex(int(start_val, 16) & ~4)[2:].upper()
                        end_val = hex(int(end_val, 16) & ~1)[2:].upper()
                    elif current[1] - 1 == next_cell[1]:
                        start_val = hex(int(start_val, 16) & ~1)[2:].upper()
                        end_val = hex(int(end_val, 16) & ~4)[2:].upper()
                elif current[1] == next_cell[1]:
                    if current[0] + 1 == next_cell[0]:
                        start_val = hex(int(start_val, 16) & ~2)[2:].upper()
                        end_val = hex(int(end_val, 16) & ~8)[2:].upper()
                    elif current[0] - 1 == next_cell[0]:
                        start_val = hex(int(start_val, 16) & ~8)[2:].upper()
                        end_val = hex(int(end_val, 16) & ~2)[2:].upper()

                maze[current[1]][current[0]] = start_val
                maze[next_cell[1]][next_cell[0]] = end_val

                stack.append(next_cell)
                not_visited.remove(next_cell)
            else:
                stack.pop()

    def set_pattern(self, width: int, height: int, not_visited: list) -> None:
        '''
        Remove the 42 pattern's nodes in order to draw the pattern
        '''
        start_x, start_y = (width - 7) // 2, (height - 5) // 2
        not_visited.remove((start_x, start_y))
        not_visited.remove((start_x, start_y + 1))
        not_visited.remove((start_x, start_y + 2))
        not_visited.remove((start_x + 1, start_y + 2))
        not_visited.remove((start_x + 2, start_y + 2))
        not_visited.remove((start_x + 2, start_y + 3))
        not_visited.remove((start_x + 2, start_y + 4))
        not_visited.remove((start_x + 4, start_y))
        not_visited.remove((start_x + 5, start_y))
        not_visited.remove((start_x + 6, start_y))
        not_visited.remove((start_x + 6, start_y + 1))
        not_visited.remove((start_x + 6, start_y + 2))
        not_visited.remove((start_x + 5, start_y + 2))
        not_visited.remove((start_x + 4, start_y + 2))
        not_visited.remove((start_x + 4, start_y + 3))
        not_visited.remove((start_x + 4, start_y + 4))
        not_visited.remove((start_x + 5, start_y + 4))
        not_visited.remove((start_x + 6, start_y + 4))

    def generate_maze(self, filename: str) -> list | None:
        '''
        Return the generated maze
        '''
        self.configs = self.set_config(filename)

        if self.configs is None:
            return None

        maze = [
            ["F" for _ in range(self.configs["WIDTH"])]
            for _ in range(self.configs["HEIGHT"])
        ]

        not_visited = []
        for x in range(self.configs["WIDTH"]):
            for y in range(self.configs["HEIGHT"]):
                not_visited.append((x, y))

        if self.configs["WIDTH"] < 9 or self.configs["HEIGHT"] < 7:
            print("Maze too small to include 42 pattern")
        else:
            self.set_pattern(
                    self.configs["WIDTH"], self.configs["HEIGHT"],
                    not_visited
                )

        if "SEED" in self.configs and self.configs["SEED"] is not None:
            random.seed(self.configs['SEED'])
        self.algo(maze, not_visited, (0, 0))

        return maze
