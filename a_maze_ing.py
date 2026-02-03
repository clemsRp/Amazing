#!/usr/bin/env python3

import sys
import mlx as m

from init import Vars, get_configs, init_variables
from utils import write_choices
from generate_maze import MazeGenerator
from draw_maze import draw_maze
from manage_window import manage_events


def main(filename: str) -> None:
    '''
    Open a window and draw the maze using minilibx
    '''
    configs: dict = get_configs(filename)
    if configs is None:
        return
    vars: Vars = Vars(configs["PERFECT"])
    vars.configs = configs
    g: MazeGenerator = MazeGenerator(vars.configs)
    vars.mlx: m.Mlx = m.Mlx()
    vars.mlx_ptr: int = vars.mlx.mlx_init()

    if not vars.mlx_ptr:
        print("mlx_init a échoué")
        return

    # Init of the multiple varaiables
    init_variables(vars, g, filename)

    # Init of the window
    vars.win_ptr: int = vars.mlx.mlx_new_window(
                vars.mlx_ptr, vars.win_width, vars.win_height,
                "!!! A-Maze-ing !!!"
            )

    write_choices(vars)

    draw_maze(vars)

    # Define the behaviour of the window depending on the key events
    manage_events(vars)

    vars.mlx.mlx_loop(vars.mlx_ptr)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Invalid number of arguments")
        sys.exit(0)

    # Show the maze using minilibx
    main(sys.argv[1])
