#!/usr/bin/env python3

import sys
import mlx as m

from generate_maze import generate_graph
from solve_maze import get_shortest_path
from draw_functions import draw_maze
from manage_window import manage_events


def get_config(filename: str) -> dict | None:
    '''
    Return the configs if they are valid, else None
    '''
    try:
        configs = {}
        with open(filename, 'r') as f:

            # Get the configs
            content = f.read()
            content = content.split("\n")
            if len(content) < 6:
                return None
            for elem in content:
                key, val = elem.split('=')
                configs[key] = val

            res = {}

            # Convert the string configs into correct types
            for (cle, val) in configs.items():
                if cle in ["WIDTH", "HEIGHT"]:
                    res[cle] = int(val)
                elif cle in ["ENTRY", "EXIT"]:
                    res[cle] = tuple(int(coor) for coor in val.split(","))
                    if len(res[cle]) != 2:
                        return None
                elif cle == "PERFECT":
                    res[cle] = val == "True"
                else:
                    res[cle] = val

            # Verify that the configs are valid
            if res["ENTRY"][0] >= res["WIDTH"]:
                return None
            if res["EXIT"][0] >= res["WIDTH"]:
                return None
            if res["ENTRY"][1] >= res["HEIGHT"]:
                return None
            if res["EXIT"][1] >= res["HEIGHT"]:
                return None

            if res["ENTRY"] == res["EXIT"]:
                return None

        return res

    except Exception:
        return None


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


def main(configs: dict) -> None:
    '''
    Open a window and draw the maze using minilibx
    '''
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

    maze = generate_graph(configs)
    path = write_output(configs, maze)

    draw_maze(
        configs, path, maze, colors, mlx, mlx_ptr,
        win_ptr, win_width, win_height, ""
    )

    # Define the behaviour of the window depending on the key events
    manage_events(
            configs, path, maze, mlx, mlx_ptr,
            win_ptr, win_width, win_height, colors
        )

    mlx.mlx_loop(mlx_ptr)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Invalid number of arguments")

    configs = get_config(sys.argv[1])
    if configs is None:
        print("Error")
        sys.exit(1)

    # Show the maze using minilibx
    main(configs)
