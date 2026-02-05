#!/usr/bin/env python3

import random
from typing import List, Tuple, Dict, Any
from init import Vars
from utils import write_output, write_choices
from mazegen import get_shortest_path
from draw_maze import draw_maze, draw_cell
from gradient import generate_gradient


def execute_choice(vars: Vars, choice: int) -> None:
    '''
    Execute moves depending on the choice
    '''
    lim: int = 4
    if not vars.configs["PERFECT"]:
        lim = 5

    # Re-generate a new maze
    if choice == 1:
        vars.maze = vars.g.generate_maze()
        vars.path = write_output(vars.configs, vars.maze)
        vars.first_path = get_shortest_path(
                    vars.configs, vars.g.get_first_maze()
            )[1]
        for k in range(len(vars.color_sets)):
            color_dict: Dict[str, Any] = vars.color_sets[k]
            color_dict["path_color"] = generate_gradient(
                color_dict["start_path"],
                color_dict["end_path"],
                len(vars.path)
            )
            color_dict["first_path_color"] = generate_gradient(
                color_dict["start_first_path"],
                color_dict["end_first_path"],
                len(vars.first_path)
            )
        draw_maze(vars)
        vars.mlx.mlx_do_sync(vars.mlx_ptr)

    # Show/Hide the shortest path from entry to exit
    elif choice == 2:

        for (x, y) in vars.path[1:-1]:
            if vars.is_hidden:
                color = vars.colors["path_color"][vars.path.index((x, y))]
            else:
                color = 0x000000
            draw_cell(vars, x, y, color)
            vars.mlx.mlx_put_image_to_window(
                vars.mlx_ptr, vars.win_ptr, vars.img_ptr,
                vars.start_x, vars.start_y
            )
            vars.mlx.mlx_do_sync(vars.mlx_ptr)

        vars.is_hidden = not vars.is_hidden

    # Show/Hide the alternative path if the maze isn't perfect
    # else do nothing
    elif choice == 3 and lim == 5:

        path: List[Tuple[int, int]] = vars.first_path[1:-1]
        for k in range(len(path)):
            x, y = path[k]
            if (x, y) in vars.path and not vars.is_hidden:
                continue
            if vars.is_hidden_2:
                color = vars.colors["first_path_color"][k]
            else:
                color = 0x000000
            draw_cell(
                vars, x, y, color
            )
            vars.mlx.mlx_put_image_to_window(
                vars.mlx_ptr, vars.win_ptr, vars.img_ptr,
                vars.start_x, vars.start_y
            )
            vars.mlx.mlx_do_sync(vars.mlx_ptr)
        vars.is_hidden_2 = not vars.is_hidden_2

    # Rotate all the maze colors
    elif choice == lim - 1:
        prev: Dict[str, int] = vars.colors
        while prev == vars.colors:
            vars.colors = random.choice(vars.color_sets)
        draw_maze(vars)
        vars.mlx.mlx_do_sync(vars.mlx_ptr)

    # Quit the mlx window
    elif choice == lim:
        vars.mlx.mlx_destroy_window(vars.mlx_ptr, vars.win_ptr)
        vars.mlx.mlx_loop_exit(vars.mlx_ptr)


def manage_events(vars: Vars) -> None:
    '''
    Manage the multiple user interactions
    '''

    def on_key(keycode: int, param: Vars) -> None:
        '''
        Detect the pressed keys
        '''
        vars: Vars = param

        lim: int = 4
        if not vars.configs["PERFECT"]:
            lim = 5

        # Detect the KEY_UP or KEY_LEFT event
        if keycode in [65362, 65361]:
            vars.prev_choice = vars.choice
            if vars.choice == 0:
                vars.choice = 1
            elif vars.choice == 1:
                vars.choice = lim
            else:
                vars.choice -= 1
            write_choices(vars, True)

        # Detect the KEY_DOWN or KEY_RIGHT event
        elif keycode in [65364, 65363]:
            vars.prev_choice = vars.choice
            if vars.choice == lim:
                vars.choice = 1
            else:
                vars.choice += 1
            write_choices(vars, True)

        # Detect the ENTER event
        elif keycode == 65421 or keycode == 65293:
            execute_choice(vars, vars.choice)

    vars.mlx.mlx_hook(
        vars.win_ptr,
        2,
        1 << 0,
        on_key,
        vars
    )
