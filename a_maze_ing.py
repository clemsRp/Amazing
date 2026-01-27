#!/usr/bin/env python3

import sys
from generate_maze import generate_graph
from solve_maze import get_shortest_path
from draw_maze import manage_window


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


def write_output(configs: dict, maze: list) -> None:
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

        # Show the maze using minilibx
        manage_window(configs, maze, path)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Invalid number of arguments")

    configs = get_config(sys.argv[1])
    if configs is None:
        print("Error")
        sys.exit(1)

    maze = generate_graph(configs)
    write_output(configs, maze)
