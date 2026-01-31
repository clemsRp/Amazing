#!/usr/bin/env python3

import sys
import random
from generate_maze import MazeGenerator
from solve_maze import get_shortest_path


class Vars:

    def __init__(self) -> None:
        '''
        Initialize all the variables in order to use them later
        '''
        self.img_ptr = None
        self.img_ptr_choice = None


def get_color_sets() -> list:
    '''
    Return the multiple combinaisons of colors
    '''
    color_sets = [
        {
            "walls": 0xFFB3BA, "entry": 0xBAFFC9, "exit": 0xBAE1FF,
            "path": 0xFFFACD, "isolate": 0xD9BAFF
        },
        {
            "walls": 0xBAE1FF, "entry": 0xFFB3BA, "exit": 0xD9BAFF,
            "path": 0xBAFFC9, "isolate": 0xFFFACD
        },
        {
            "walls": 0xD9BAFF, "entry": 0xFFFACD, "exit": 0xBAE1FF,
            "path": 0xFFB3BA, "isolate": 0xBAFFC9
        },
        {
            "walls": 0xBAFFC9, "entry": 0xD9BAFF, "exit": 0xFFFACD,
            "path": 0xBAE1FF, "isolate": 0xFFB3BA
        },
        {
            "walls": 0xFFFACD, "entry": 0xBAE1FF, "exit": 0xBAFFC9,
            "path": 0xD9BAFF, "isolate": 0xFFB3BA
        },
        {
            "walls": 0xBAE1FF, "entry": 0xD9BAFF, "exit": 0xFFB3BA,
            "path": 0xBAFFC9, "isolate": 0xFFFACD
        },
        {
            "walls": 0xFFB3BA, "entry": 0xBAE1FF, "exit": 0xBAFFC9,
            "path": 0xD9BAFF, "isolate": 0xFFFACD
        },
        {
            "walls": 0xD9BAFF, "entry": 0xBAFFC9, "exit": 0xFFB3BA,
            "path": 0xBAE1FF, "isolate": 0xFFFACD
        },
        {
            "walls": 0xBAFFC9, "entry": 0xFFFACD, "exit": 0xD9BAFF,
            "path": 0xFFB3BA, "isolate": 0xBAE1FF
        },
        {
            "walls": 0xFFFACD, "entry": 0xBAFFC9, "exit": 0xBAE1FF,
            "path": 0xD9BAFF, "isolate": 0xFFB3BA
        }
    ]

    return color_sets


def write_output(configs: dict, maze: list) -> list:
    '''
    Write the maze in the 'output_file' file
    '''
    # Get the shortest path and the brut path
    shortest_path, path = get_shortest_path(configs, maze)

    with open(configs["OUTPUT_FILE"], 'w') as f:
        # Write the maze in the output file
        for line in maze:
            for cell in line:
                f.write(str(cell))
            f.write("\n")
        f.write("\n")

        # Write the entry and exit coordinate and the path in the output file
        f.write(str(configs["ENTRY"][0]) + ",")
        f.write(str(configs["ENTRY"][1]) + "\n")
        f.write(str(configs["EXIT"][0]) + ",")
        f.write(str(configs["EXIT"][1]) + "\n")
        f.write(shortest_path + "\n")

    return path


def init_variables(vars: Vars, g: MazeGenerator, filename: str) -> None:
    '''
    Init the vars class with all the variables
    '''
    vars.maze = g.generate_maze(filename)
    if vars.maze is None:
        sys.exit(0)

    vars.g = g
    vars.filename = filename
    vars.configs = g.get_configs()
    vars.path = write_output(vars.configs, vars.maze)

    vars.win_width = 3840
    vars.win_height = 1850
    vars.cell_width = (vars.win_width - 250) // vars.configs["WIDTH"]
    if vars.configs["HEIGHT"] >= vars.configs["WIDTH"]:
        vars.cell_width = (vars.win_height - 250) // vars.configs["HEIGHT"]
    vars.cell_width = min(vars.cell_width, 50)
    vars.border = int(vars.cell_width * 14 / 100)
    vars.img_width = 2 * vars.border
    vars.img_width += vars.cell_width * vars.configs["WIDTH"]
    vars.img_height = 2 * vars.border
    vars.img_height += vars.cell_width * vars.configs["HEIGHT"]
    vars.start_x = (vars.win_width - vars.img_width) // 2
    vars.start_y = 0

    vars.color_sets = get_color_sets()
    vars.colors = random.choice(vars.color_sets)

    vars.choice = 0
    vars.is_hidden = True
