#!/usr/bin/env python3

import random
import mlx as m
from mazegen import get_shortest_path
from mazegen import MazeGenerator
from gradient import generate_gradient


class Vars:

    def __init__(
                self, g: MazeGenerator, filename: str, configs: dict
            ) -> None:
        '''
        Init the class in order to stock all the variables
        '''
        from utils import write_output

        self.img_ptr: list
        self.img_ptr_choice: list
        if configs["PERFECT"]:
            self.choices: list = [
                "Re-generate a new maze",
                "Show/Hide path from entry to exit",
                "Rotate maze colors",
                "Quit"
            ]
        else:
            self.choices = [
                "Re-generate a new maze",
                "Show/Hide path from entry to exit",
                "Show/Hide alternative path",
                "Rotate maze colors",
                "Quit"
            ]
        self.configs: dict = configs
        self.g: MazeGenerator = g

        # Generate maze
        self.maze: list = g.generate_maze()
        if self.maze is None:
            raise ValueError("Maze generation failed")

        # Paths
        self.path: list = write_output(self.configs, self.maze)
        self.first_path: list = get_shortest_path(
            self.configs, self.g.get_first_maze()
        )[1]

        # Window size
        self.win_width: int = 3840
        self.win_height: int = 1850

        # Cell size
        self.cell_width: int = (self.win_width - 250) // self.configs["WIDTH"]
        if self.configs["HEIGHT"] >= self.configs["WIDTH"]:
            self.cell_width = (self.win_height - 250) // self.configs["HEIGHT"]
        self.cell_width = min(self.cell_width, 50)

        # Cell border
        self.border: int = int(self.cell_width * 14 / 100)

        # Menu line size
        self.line: int = 20

        # Maze image size
        self.img_width: int = (
            2 * self.border + self.cell_width * self.configs["WIDTH"]
        )
        self.img_height: int = (
            2 * self.border + self.cell_width * self.configs["HEIGHT"]
        )

        # Maze position
        self.start_x: int = (self.win_width - self.img_width) // 2
        self.start_y: int = 0

        # Colors
        self.color_sets: list = get_color_sets()
        for color in self.color_sets:
            color["path_color"] = generate_gradient(
                color["start_path"],
                color["end_path"],
                len(self.path),
            )
            color["first_path_color"] = generate_gradient(
                color["start_first_path"],
                color["end_first_path"],
                len(self.first_path),
            )

        self.colors: dict = random.choice(self.color_sets)

        # Display options
        self.choice: int = 0
        self.prev_choice: int = 0
        self.is_hidden: bool = True
        self.is_hidden_2: bool = True

        self.data: list
        self.size_line: int

        # MLX
        self.mlx: m.Mlx = m.Mlx()
        self.mlx_ptr: int = self.mlx.mlx_init()

        # Init of the window
        self.win_ptr: int = self.mlx.mlx_new_window(
                self.mlx_ptr, self.win_width, self.win_height,
                "!!! A-Maze-ing !!!"
            )


def get_configs(filename: str) -> dict:
    '''
    Return the configs if they are valid, else None
    '''
    try:
        configs: dict = {}
        with open(filename, 'r') as f:

            # Get the configs
            first_content: str = f.read()
            content: list = first_content.split("\n")
            total: int = 0
            for elem in content:
                if elem == "":
                    continue
                if elem[0] != "#":
                    res = elem.split('=')
                    if len(res) != 2:
                        raise Exception("Line format must be KEY=VALUE")
                    key: str
                    val: str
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
                        raise Exception("Invalid coordinate, "
                                        "must have only 2 values")
                elif cle == "PERFECT":
                    if val not in ["True", "False"]:
                        raise Exception("Perfect param must be "
                                        "'True' or 'False'")
                    res[cle] = val == "True"
                elif cle == "SEED":
                    if val == "None":
                        res[cle] = None
                    else:
                        res[cle] = int(val)
                elif cle == "ALGORITHM":
                    algo = val.lower()
                    if algo not in ["dfs", "prim", "kruskal"]:
                        raise Exception(
                            "Invalid algorithm. options: "
                            "dfs, prim, kruskal"
                        )
                    res[cle] = algo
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
            if res["ENTRY"][0] < 0 or res["ENTRY"][1] < 0:
                raise Exception("Entry coordinates must be positives")
            if res["EXIT"][0] < 0 or res["EXIT"][1] < 0:
                raise Exception("Exit coordinates must be positives")
            if res["ENTRY"][0] >= res["WIDTH"]:
                raise Exception("Entry coordinates are not "
                                "inside the maze limits")
            if res["EXIT"][0] >= res["WIDTH"]:
                raise Exception("Exit coordinates are not "
                                "inside the maze limits")
            if res["ENTRY"][1] >= res["HEIGHT"]:
                raise Exception("Entry coordinates are not "
                                "inside the maze limits")
            if res["EXIT"][1] >= res["HEIGHT"]:
                raise Exception("Exit coordinates are not "
                                "inside the maze limits")
            if res["ENTRY"] == res["EXIT"]:
                raise Exception("Entry and exit must be different")

        return res

    except Exception as e:
        print("Error:", e)
        return {"res": None}


def get_color_sets() -> list:
    '''
    Return the color sets that will be used for the visualization
    '''
    color_sets: list = [
        {
            "walls": 0x70C1B3,
            "entry": 0xFFD166,
            "exit": 0xFF8FAB,
            "start_path": 0xFFFBE6,
            "end_path": 0xFFD93D,
            "start_first_path": 0xF3E8FF,
            "end_first_path": 0x9B5DE5,
            "isolate": 0xFFFFFF
        },
        {
            "walls": 0x6195ED,
            "entry": 0xFFB703,
            "exit": 0x8ECAE6,
            "start_path": 0xFFF5E1,
            "end_path": 0xFFA500,
            "start_first_path": 0xFFF1F8,
            "end_first_path": 0xD16BA5,
            "isolate": 0xFFFFFF
        },
        {
            "walls": 0xFFC7A2,
            "entry": 0xFFF1C1,
            "exit": 0xFFAD5C,
            "start_path": 0xE6F5FF,
            "end_path": 0x3A86FF,
            "start_first_path": 0xFBEAFF,
            "end_first_path": 0xB5179E,
            "isolate": 0xFFFFFF
        },
        {
            "walls": 0x55C1A2,
            "entry": 0xFFD6A5,
            "exit": 0xFFADAD,
            "start_path": 0xFFEBF0,
            "end_path": 0xFF6B9D,
            "start_first_path": 0xEAF6FF,
            "end_first_path": 0x4361EE,
            "isolate": 0xFFFFFF
        },
        {
            "walls": 0xD1C4E9,
            "entry": 0xE9C46A,
            "exit": 0xF4A261,
            "start_path": 0xE8FFF9,
            "end_path": 0x00D9A5,
            "start_first_path": 0xF3E5FF,
            "end_first_path": 0x7B2CBF,
            "isolate": 0xFFFFFF
        }
    ]
    return color_sets
<<<<<<< HEAD


def init_variables(vars: Vars, g: MazeGenerator, filename: str) -> None:
    '''
    Init the vars class with all the variables
    '''
    from utils import write_output

    vars.maze: list = g.generate_maze()
    if vars.maze is None:
        return

    vars.g: MazeGenerator = g

    # Get the path, first path and write the output in the filename file
    vars.path: list = write_output(vars.configs, vars.maze)
    vars.first_path: list = get_shortest_path(
                vars.configs, vars.g.get_first_maze()
        )[1]

    # Set the window width/height
    vars.win_width: int = 3840
    vars.win_height: int = 1850

    # Set the cell size
    vars.cell_width: int = (vars.win_width - 250) // vars.configs["WIDTH"]
    if vars.configs["HEIGHT"] >= vars.configs["WIDTH"]:
        vars.cell_width = (vars.win_height - 250) // vars.configs["HEIGHT"]
    vars.cell_width = min(vars.cell_width, 50)

    # Set the width of the walls of a cell
    vars.border: int = int(vars.cell_width * 14 / 100)

    # Set the line size for the menu
    vars.line: int = 20

    # Maze img width
    vars.img_width: int = 2 * vars.border
    vars.img_width += vars.cell_width * vars.configs["WIDTH"]

    # Maze height height
    vars.img_height: int = 2 * vars.border
    vars.img_height += vars.cell_width * vars.configs["HEIGHT"]

    # Start of the maze img inside the window
    vars.start_x: int = (vars.win_width - vars.img_width) // 2
    vars.start_y: int = 0

    # Set the colors varaibles adding the gradient variables
    vars.color_sets: list = get_color_sets()
    for color in vars.color_sets:
        color["path_color"] = generate_gradient(
            color["start_path"], color["end_path"], len(vars.path)
        )
        color["first_path_color"] = generate_gradient(
                color["start_first_path"],
                color["end_first_path"],
                len(vars.first_path)
            )

    # Chose a random combinaision of colors
    vars.colors: dict = random.choice(vars.color_sets)

    # Set some other varaibles for the choice and the display of the paths
    vars.choice: int = 0
    vars.prev_choice: int = 0
    vars.is_hidden: bool = True
    vars.is_hidden_2: bool = True
=======
>>>>>>> 44b979429b927c4dd274e597a3d98594b9db974a
