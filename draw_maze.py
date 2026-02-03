#!/usr/bin/env python3

from init import Vars
from draw_functions import draw_rectangle


def draw_borders(vars: Vars) -> None:
    '''
    Draw the external borders of the maze
    '''
    # North
    draw_rectangle(
        0, 0,
        vars.img_width, vars.border,
        vars.colors["walls"], vars.data, vars.size_line
    )

    # West
    draw_rectangle(
        0, 0,
        vars.border, vars.img_height,
        vars.colors["walls"], vars.data, vars.size_line
    )

    # South
    draw_rectangle(
        0, vars.img_height - vars.border,
        vars.img_width, vars.border,
        vars.colors["walls"], vars.data, vars.size_line
    )

    # East
    draw_rectangle(
        vars.img_width - vars.border, 0,
        vars.border, vars.img_height,
        vars.colors["walls"], vars.data, vars.size_line
    )


def draw_walls(vars: Vars, x: int, y: int) -> None:
    '''
    Draw the walls of a cell
    '''
    num: str = vars.maze[y][x]
    temp_num: str = bin(int(num, 16))[2:]
    bin_num: str = "0" * (4 - len(temp_num)) + temp_num

    # West
    if bin_num[0] == "1":
        draw_rectangle(
            x * vars.cell_width + vars.border,
            y * vars.cell_width + vars.border,
            vars.border, vars.cell_width, vars.colors["walls"],
            vars.data, vars.size_line
        )

    # South
    if bin_num[1] == "1":
        draw_rectangle(
            x * vars.cell_width + vars.border,
            (y + 1) * vars.cell_width,
            vars.cell_width, vars.border, vars.colors["walls"],
            vars.data, vars.size_line
        )

    # East
    if bin_num[2] == "1":
        draw_rectangle(
            (x + 1) * vars.cell_width,
            y * vars.cell_width + vars.border,
            vars.border, vars.cell_width, vars.colors["walls"],
            vars.data, vars.size_line
        )

    # North
    if bin_num[3] == "1":
        draw_rectangle(
            x * vars.cell_width + vars.border,
            y * vars.cell_width + vars.border,
            vars.cell_width, vars.border, vars.colors["walls"],
            vars.data, vars.size_line
        )


def draw_corners(vars: Vars, x: int, y: int) -> None:
    '''
    Draw the corners of a cell if needed
    '''
    # Bottom Right
    cond1: bool = x + 1 < vars.configs["WIDTH"] and x + 1 >= 0
    cond2: bool = y + 1 < vars.configs["HEIGHT"] and y + 1 >= 0
    if cond1 and cond2:
        num: str = vars.maze[y + 1][x + 1]
        temp_num: str = bin(int(num, 16))[2:]
        bin_num: str = "0" * (4 - len(temp_num)) + temp_num
        if bin_num[0] == "1" and bin_num[3] == "1":
            draw_rectangle(
                (x + 1) * vars.cell_width,
                (y + 1) * vars.cell_width,
                vars.border, vars.border, vars.colors["walls"],
                vars.data, vars.size_line
            )

    # Bottom Left
    cond1: bool = x - 1 < vars.configs["WIDTH"] and x - 1 >= 0
    cond2: bool = y + 1 < vars.configs["HEIGHT"] and y + 1 >= 0
    if cond1 and cond2:
        num: str = vars.maze[y + 1][x - 1]
        temp_num: str = bin(int(num, 16))[2:]
        bin_num: str = "0" * (4 - len(temp_num)) + temp_num
        if bin_num[2] == "1" and bin_num[3] == "1":
            draw_rectangle(
                x * vars.cell_width + vars.border,
                (y + 1) * vars.cell_width,
                vars.border, vars.border, vars.colors["walls"],
                vars.data, vars.size_line
            )

    # Top Left
    cond1: bool = x - 1 < vars.configs["WIDTH"] and x - 1 >= 0
    cond2: bool = y - 1 < vars.configs["HEIGHT"] and y - 1 >= 0
    if cond1 and cond2:
        num: str = vars.maze[y - 1][x - 1]
        temp_num: str = bin(int(num, 16))[2:]
        bin_num: str = "0" * (4 - len(temp_num)) + temp_num
        if bin_num[2] == "1" and bin_num[1] == "1":
            draw_rectangle(
                x * vars.cell_width + vars.border,
                y * vars.cell_width + vars.border,
                vars.border, vars.border, vars.colors["walls"],
                vars.data, vars.size_line
            )

    # Top Right
    cond1: bool = x + 1 < vars.configs["WIDTH"] and x + 1 >= 0
    cond2: bool = y - 1 < vars.configs["HEIGHT"] and y - 1 >= 0
    if cond1 and cond2:
        num: str = vars.maze[y - 1][x + 1]
        temp_num: str = bin(int(num, 16))[2:]
        bin_num: str = "0" * (4 - len(temp_num)) + temp_num
        if bin_num[0] == "1" and bin_num[1] == "1":
            draw_rectangle(
                (x + 1) * vars.cell_width,
                y * vars.cell_width + vars.border,
                vars.border, vars.border, vars.colors["walls"],
                vars.data, vars.size_line
            )


def draw_cell(vars: Vars, x: int, y: int, path_color: int = None) -> None:
    '''
    Draw a cell color and her walls in the maze
    '''
    color: int = 0x000000
    if (x, y) == vars.configs["ENTRY"]:
        color = vars.colors["entry"]
    elif (x, y) == vars.configs["EXIT"]:
        color = vars.colors["exit"]
    elif (x, y) in vars.path and not vars.is_hidden:
        color = vars.colors["path_color"][vars.path.index((x, y))]
    elif (x, y) in vars.first_path and not vars.is_hidden_2:
        color = vars.colors["first_path_color"][vars.first_path.index((x, y))]
    elif vars.maze[y][x] == "F":
        color = vars.colors["isolate"]

    if path_color is not None:
        color = path_color

    draw_rectangle(
            x * vars.cell_width + vars.border,
            y * vars.cell_width + vars.border,
            vars.cell_width, vars.cell_width, color,
            vars.data, vars.size_line
        )

    draw_walls(vars, x, y)

    draw_corners(vars, x, y)


def draw_maze(vars: Vars) -> None:
    '''
    Draw the maze inside the window
    '''

    # Init new image
    vars.img_ptr = vars.mlx.mlx_new_image(
        vars.mlx_ptr, vars.img_width, vars.img_height
    )
    # Get datas from new image
    vars.data, bpp, vars.size_line, format = (
        vars.mlx.mlx_get_data_addr(vars.img_ptr)
    )

    # Draw the external borders
    draw_borders(vars)

    # Draw the cells of the maze
    for x in range(vars.configs["WIDTH"]):
        for y in range(vars.configs["HEIGHT"]):
            draw_cell(vars, x, y)

    vars.mlx.mlx_put_image_to_window(
                vars.mlx_ptr, vars.win_ptr, vars.img_ptr,
                vars.start_x, vars.start_y
            )

    # Wait the end of all the drawing functions
    vars.mlx.mlx_do_sync(vars.mlx_ptr)
