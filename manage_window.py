#!/usr/bin/env python3

import random
import time
from init import Vars
from utils import write_output, write_choices
from draw_maze import draw_maze, draw_cell
from gradient import generate_gradient


def execute_choice(vars: Vars, choice: int) -> None:
    '''
    Execute moves depending on the choice
    '''
    if choice == 1:
        vars.maze = vars.g.generate_maze()
        vars.path = write_output(vars.configs, vars.maze)
        for color in vars.color_sets:
            color["path_color"] = generate_gradient(
                color["start_path"], color["end_path"], len(vars.path) - 1
            )
        draw_maze(vars)
        vars.mlx.mlx_do_sync(vars.mlx_ptr)
    elif choice == 2:
        draw_maze(vars)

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
            cond = vars.configs["WIDTH"] * vars.configs["HEIGHT"] < 3000
            if not vars.is_hidden and cond:
                time.sleep(0.000001)
            vars.mlx.mlx_do_sync(vars.mlx_ptr)

        vars.is_hidden = not vars.is_hidden
    elif choice == 3:
        prev = vars.colors
        while prev == vars.colors:
            vars.colors = random.choice(vars.color_sets)
        draw_maze(vars)
        vars.mlx.mlx_do_sync(vars.mlx_ptr)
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
            write_choices(vars)

        elif keycode in [65364, 65363]:
            if vars.choice == 4:
                vars.choice = 1
            else:
                vars.choice += 1
            write_choices(vars)

        elif keycode == 65421 or keycode == 65293:
            execute_choice(vars, vars.choice)

    vars.mlx.mlx_hook(
        vars.win_ptr,
        2,
        1 << 0,
        on_key,
        (vars)
    )
