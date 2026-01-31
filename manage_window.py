#!/usr/bin/env python3

import random
import time
from utils import Vars, write_output
from draw_functions import draw_maze, draw_cell, write_choices


def execute_choice(vars: Vars, choice: int) -> None:
    '''
    Execute moves depending on the choice
    '''
    if choice == 1:
        vars.maze = vars.g.generate_maze(vars.filename)
        vars.configs = vars.g.get_configs()
        vars.path = write_output(vars.configs, vars.maze)
        draw_maze(vars)
    elif choice == 2:
        draw_maze(vars)
        if vars.is_hidden:
            for (x, y) in vars.path[1:-1]:
                draw_cell(vars, x, y, vars.colors["path"])
                vars.mlx.mlx_put_image_to_window(
                    vars.mlx_ptr, vars.win_ptr, vars.img_ptr,
                    vars.start_x, vars.start_y
                )
                time.sleep(0.0003)
        else:
            for (x, y) in vars.path[1:-1]:
                draw_cell(vars, x, y, 0x000000)
                vars.mlx.mlx_put_image_to_window(
                    vars.mlx_ptr, vars.win_ptr, vars.img_ptr,
                    vars.start_x, vars.start_y
                )
        vars.is_hidden = not vars.is_hidden
    elif choice == 3:
        vars.colors = random.choice(vars.color_sets)
        draw_maze(vars)
    elif choice == 4:
        vars.mlx.mlx_destroy_window(vars.mlx_ptr, vars.win_ptr)
        vars.mlx.mlx_loop_exit(vars.mlx_ptr)


def manage_events(vars: Vars) -> None:
    '''
    Manage the multiple user interactions
    '''

    def on_key(keycode, param) -> None:
        '''
        Detect the pressed keys
        '''
        vars = param

        if keycode in [65362, 65361]:
            if vars.choice == 0:
                vars.choice = 1
            elif vars.choice == 1:
                vars.choice = 4
            else:
                vars.choice -= 1
            vars.mlx.mlx_clear_window(vars.mlx_ptr, vars.win_ptr)
            write_choices(vars)
            vars.mlx.mlx_put_image_to_window(
                    vars.mlx_ptr, vars.win_ptr, vars.img_ptr,
                    vars.start_x, vars.start_y
                )

        elif keycode in [65364, 65363]:
            if vars.choice == 4:
                vars.choice = 1
            else:
                vars.choice += 1
            vars.mlx.mlx_clear_window(vars.mlx_ptr, vars.win_ptr)
            write_choices(vars)
            vars.mlx.mlx_put_image_to_window(
                    vars.mlx_ptr, vars.win_ptr, vars.img_ptr,
                    vars.start_x, vars.start_y
                )

        elif keycode == 65421 or keycode == 65293:
            execute_choice(vars, vars.choice)

    vars.mlx.mlx_hook(
        vars.win_ptr,
        2,
        1 << 0,
        on_key,
        (vars)
    )
