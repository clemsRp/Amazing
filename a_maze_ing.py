#!/usr/bin/env python3

import sys

from typing import Dict, Any
from init import Vars, get_configs
from utils import write_choices
from mazegen import MazeGenerator
from draw_maze import draw_maze
from manage_window import manage_events


def main(filename: str) -> None:
    '''
    Open a window and draw the maze using minilibx
    '''
    configs: Dict[str, Any] = get_configs(filename)
    if "res" in configs and configs["res"] is None:
        return
    g: MazeGenerator = MazeGenerator(configs)
    vars: Vars = Vars(g, filename, configs)

    if not vars.mlx_ptr:
        print("mlx_init a échoué")
        return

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
