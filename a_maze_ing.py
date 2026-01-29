#!/usr/bin/env python3

import sys
import mlx as m

from generate_maze import MazeGenerator
from solve_maze import get_shortest_path
from draw_functions import draw_maze
from manage_window import manage_events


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


def main(filename: str) -> None:
    '''
    Open a window and draw the maze using minilibx
    '''
    g = MazeGenerator()
    mlx = m.Mlx()
    mlx_ptr = mlx.mlx_init()

    if not mlx_ptr:
        print("mlx_init a échoué")
        exit(0)

    win_width = 3840
    win_height = 1850

    # Init of the window
    win_ptr = mlx.mlx_new_window(
                mlx_ptr, win_width, win_height, "!!! A-Maze-ing !!!"
            )

    colors = {
        "entry": 0x800080,
        "exit": 0xFF0000,
        "path": 0x000000,
        "isolate": 0xD3D3D3,
        "walls": 0xFFFF00
    }

    maze = g.generate_maze(filename)
    configs = g.get_configs()
    path = write_output(configs, maze)

    draw_maze(
        configs, path, maze, colors, mlx, mlx_ptr,
        win_ptr, win_width, win_height, ""
    )

    # Define the behaviour of the window depending on the key events
    manage_events(
            filename, configs, path, maze, mlx, mlx_ptr,
            win_ptr, win_width, win_height, colors
        )

    mlx.mlx_loop(mlx_ptr)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Invalid number of arguments")

    # Show the maze using minilibx
    main(sys.argv[1])
