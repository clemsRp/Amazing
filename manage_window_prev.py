#!/usr/bin/env python3

import mlx as m
import random
from draw_functions import draw_maze, draw_rectangle
from generate_maze import MazeGenerator


def draw_path_cell(
            maze: list, x: int, y: int, cell_width: int,
            border: int, color: int, data: list, size_line: int
        ) -> None:
    '''
    Draw a path cell
    '''
    temp_num = bin(int(maze[y][x], 16))[2:]
    bin_num = "0" * (4 - len(temp_num)) + temp_num

    # West
    if bin_num[0] == "0":
        draw_rectangle(
            x * cell_width + border, y * cell_width, border,
            cell_width + 2 * border, color, data, size_line
        )

    # South wall
    if bin_num[1] == "0":
        draw_rectangle(
            x * cell_width, (y + 1) * cell_width,
            cell_width + 2 * border, border, color, data, size_line
        )

    # East wall
    if bin_num[2] == "0":
        draw_rectangle(
            (x + 1) * cell_width, y * cell_width, border,
            cell_width + 2 * border, color, data, size_line
        )

    # North wall
    if bin_num[3] == "0":
        draw_rectangle(
            x * cell_width, y * cell_width + border, cell_width + 2 * border,
            border, color, data, size_line
        )


def manage_events(
            filename: str, configs: dict, path: list, maze: list,
            mlx: m.Mlx, mlx_ptr: int, win_ptr: int,
            win_width: int, win_height: int, color_sets: list, colors: dict
        ) -> None:
    '''
    Manage the key events
    '''
    choice = 0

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
            filename,
            configs,
            mlx,
            mlx_ptr,
            win_ptr,
            win_width,
            win_height,
        ) = param

        nonlocal choice
        nonlocal maze
        nonlocal path
        nonlocal color_sets
        nonlocal colors

        # 1
        if keycode in (65436, 49) and choice != 1:
            choice = 1
            mlx.mlx_clear_window(mlx_ptr, win_ptr)
            draw_maze(
                configs, path, maze, colors, mlx, mlx_ptr,
                win_ptr, win_width, win_height, choice
            )

        # 2
        elif keycode in (65433, 50) and choice != 2:
            choice = 2
            mlx.mlx_clear_window(mlx_ptr, win_ptr)
            draw_maze(
                configs, path, maze, colors, mlx, mlx_ptr,
                win_ptr, win_width, win_height, choice
            )

        # 3
        elif keycode in (65435, 51) and choice != 3:
            choice = 3
            mlx.mlx_clear_window(mlx_ptr, win_ptr)
            draw_maze(
                configs, path, maze, colors, mlx, mlx_ptr,
                win_ptr, win_width, win_height, choice
            )

        # 4
        elif keycode in (65430, 52) and choice != 4:
            choice = 4
            mlx.mlx_clear_window(mlx_ptr, win_ptr)
            draw_maze(
                configs, path, maze, colors, mlx, mlx_ptr,
                win_ptr, win_width, win_height, choice
            )

        # 5
        elif keycode in (65437, 53) and choice != 5:
            choice = 5
            mlx.mlx_clear_window(mlx_ptr, win_ptr)
            draw_maze(
                configs, path, maze, colors, mlx, mlx_ptr,
                win_ptr, win_width, win_height, choice
            )

        # BACKSPACE
        elif keycode == 65288 and choice != 0:
            choice = 0
            mlx.mlx_clear_window(mlx_ptr, win_ptr)
            draw_maze(
                configs, path, maze, colors, mlx, mlx_ptr,
                win_ptr, win_width, win_height, choice
            )

        # ENTER
        elif keycode in (65293, 65421) and choice in [1, 2, 3, 4, 5]:
            mlx.mlx_clear_window(mlx_ptr, win_ptr)

            if choice == 1:
                from a_maze_ing import write_output

                choice = 0
                g = MazeGenerator()
                maze = g.generate_maze(filename)
                configs = g.get_configs()
                path = write_output(configs, maze)
                colors = random.choice(color_sets)

                draw_maze(
                    configs, path, maze, colors, mlx, mlx_ptr,                    win_ptr, win_width, win_height, choice
                )

            elif choice == 2:
                choice = 0
                if colors["path"] == 0x0000FF:
                    colors["path"] = 0x000000
                else:
                    colors["path"] = 0x0000FF

                draw_maze(
                    configs, path, maze, colors, mlx, mlx_ptr,
                    win_ptr, win_width, win_height, choice
                )

            elif choice == 3:
                choice = 0
                colors["walls"] = random_color()
                draw_maze(
                    configs, path, maze, colors, mlx, mlx_ptr,
                    win_ptr, win_width, win_height, choice
                )

            elif choice == 4:
                choice = 0
                colors = random.choice(color_sets)
                draw_maze(
                    configs, path, maze, colors, mlx, mlx_ptr,
                    win_ptr, win_width, win_height, choice
                )

            elif choice == 5:
                mlx.mlx_destroy_window(mlx_ptr, win_ptr)
                mlx.mlx_loop_exit(mlx_ptr)

    mlx.mlx_hook(
        win_ptr,
        2,
        1 << 0,
        on_event,
        (
            filename, configs, mlx, mlx_ptr,
            win_ptr, win_width, win_height
        )
    )
