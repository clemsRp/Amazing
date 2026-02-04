#!/usr/bin/env python3

from typing import Dict, Any, List, Tuple
from init import Vars
from mazegen import get_shortest_path
from draw_functions import draw_rectangle


def write_output(
            configs: Dict[str, Any], maze: List[List[str]]
        ) -> List[List[str]]:
    '''
    Write the maze in the 'output_file' file
    '''
    # Get the shortest path and the brut path
    shortest_path: str
    path: List[Tuple[int, int]]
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


def write_choices(vars: Vars, state: bool = False) -> None:
    '''
    Write the menu
    '''
    # Set the position of the menu
    start_x: int = vars.win_width // 2 - 165
    start_y: int = (vars.win_height + vars.img_height) // 2 - 50

    # Init the img if needed
    if vars.img_ptr_choice is None:
        vars.img_ptr_choice = [
                vars.mlx.mlx_new_image(
                    vars.mlx_ptr, 350, vars.line
                ) for k in range(len(vars.choices))
        ]

        vars.mlx.mlx_string_put(
            vars.mlx_ptr, vars.win_ptr,
            start_x + 87, start_y - int(1.3 * vars.line),
            0xFFFFFF, "=== A-Maze-ing ==="
        )

    # Get the menu img variables
    img_datas: List[List[int]] = [
        vars.mlx.mlx_get_data_addr(vars.img_ptr_choice[k])
        for k in range(len(vars.choices))
    ]

    # Color the background of each choice
    for k in range(len(vars.choices)):
        if k not in [vars.choice - 1, vars.prev_choice - 1] and state:
            continue
        back_color: int = 0x000000
        if k == vars.choice - 1:
            back_color = 0xFFFFFF
        draw_rectangle(
            0, 0, 350, vars.line,
            back_color, img_datas[k][0], img_datas[k][2]
        )

        # Add the image to the window
        vars.mlx.mlx_put_image_to_window(
            vars.mlx_ptr, vars.win_ptr, vars.img_ptr_choice[k],
            start_x, start_y + k * vars.line
        )

    # Wait a LOT for the functions end
    vars.mlx.mlx_do_sync(vars.mlx_ptr)
    vars.mlx.mlx_do_sync(vars.mlx_ptr)
    vars.mlx.mlx_do_sync(vars.mlx_ptr)

    # Write all the choices on the menu
    for k in range(len(vars.choices)):
        if k not in [vars.choice - 1, vars.prev_choice - 1] and state:
            continue
        color: int = 0xFFFFFF
        if k == vars.choice - 1:
            color = 0x000000
        vars.mlx.mlx_string_put(
            vars.mlx_ptr, vars.win_ptr,
            start_x + 10, start_y + k * vars.line,
            color, vars.choices[k]
        )
