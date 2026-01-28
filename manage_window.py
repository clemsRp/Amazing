#!/usr/bin/env python3

import mlx as m
import random
from draw_functions import draw_maze
from generate_maze import generate_graph


def manage_events(
            configs: dict, path: list, maze: list,
            mlx: m.Mlx, mlx_ptr: int, win_ptr: int,
            win_width: int, win_height: int, colors: list
        ) -> None:
    '''
    Manage the key events
    '''
    choice = ""

    def random_color() -> int:
        '''
        Return a color in hexa randomly generated
        '''
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        return (r << 16) | (g << 8) | b

    def on_event(keycode, param) -> None:
        '''
        Define the behaviours depending on the key events
        '''
        (
            configs,
            path,
            maze,
            mlx,
            mlx_ptr,
            win_ptr,
            win_width,
            win_height,
            colors
        ) = param

        nonlocal choice

        # 1
        if keycode in (65436, 49) and choice != "1":
            choice = "1"
            mlx.mlx_clear_window(mlx_ptr, win_ptr)
            draw_maze(
                configs, path, maze, colors, mlx, mlx_ptr,
                win_ptr, win_width, win_height, choice
            )

        # 2
        elif keycode in (65433, 50) and choice != "2":
            choice = "2"
            mlx.mlx_clear_window(mlx_ptr, win_ptr)
            draw_maze(
                configs, path, maze, colors, mlx, mlx_ptr,
                win_ptr, win_width, win_height, choice
            )

        # 3
        elif keycode in (65435, 51) and choice != "3":
            choice = "3"
            mlx.mlx_clear_window(mlx_ptr, win_ptr)
            draw_maze(
                configs, path, maze, colors, mlx, mlx_ptr,
                win_ptr, win_width, win_height, choice
            )

        # 4
        elif keycode in (65430, 52) and choice != "4":
            choice = "4"
            mlx.mlx_clear_window(mlx_ptr, win_ptr)
            draw_maze(
                configs, path, maze, colors, mlx, mlx_ptr,
                win_ptr, win_width, win_height, choice
            )

        # BACKSPACE
        elif keycode == 65288 and choice != "":
            choice = choice[:-1]
            mlx.mlx_clear_window(mlx_ptr, win_ptr)
            draw_maze(
                configs, path, maze, colors, mlx, mlx_ptr,
                win_ptr, win_width, win_height, choice
            )

        # ENTER
        elif keycode in (65293, 65421) and choice in ["1", "2", "3", "4"]:
            mlx.mlx_clear_window(mlx_ptr, win_ptr)

            if choice == "1":
                from a_maze_ing import write_output

                choice = ""
                maze = generate_graph(configs)
                path = write_output(configs, maze)
                colors = {
                    "entry": 0x800080,
                    "exit": 0xFF0000,
                    "path": 0x000000,
                    "isolate": 0xD3D3D3,
                    "walls": 0xFFFF00
                }
                draw_maze(
                    configs, path, maze, colors, mlx, mlx_ptr,
                    win_ptr, win_width, win_height, choice
                )

            elif choice == "2":
                choice = ""
                if colors["path"] == 0x0000FF:
                    colors["path"] = 0x000000
                else:
                    colors["path"] = 0x0000FF
                draw_maze(
                    configs, path, maze, colors, mlx, mlx_ptr,
                    win_ptr, win_width, win_height, choice
                )

            elif choice == "3":
                choice = ""
                colors["walls"] = random_color()
                draw_maze(
                    configs, path, maze, colors, mlx, mlx_ptr,
                    win_ptr, win_width, win_height, choice
                )

            elif choice == "4":
                mlx.mlx_destroy_window(mlx_ptr, win_ptr)
                mlx.mlx_loop_exit(mlx_ptr)

    mlx.mlx_hook(
        win_ptr,
        2,
        1 << 0,
        on_event,
        (
            configs, path, maze, mlx, mlx_ptr,
            win_ptr, win_width, win_height, colors
        )
    )
