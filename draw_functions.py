#!/usr/bin/env python3

# import mlx as m

from utils import Vars


def put_pixel(
            data: list, x: int, y: int, color: int, size_line: int
        ) -> None:
    '''
    Change the color of a pixel in an image at (x, y)
    '''
    index = y * size_line + x * 4
    data[index] = color & 0xFF
    data[index + 1] = (color >> 8) & 0xFF
    data[index + 2] = (color >> 16) & 0xFF
    data[index + 3] = 255


def draw_rectangle(
            x: int, y: int, width: int, height: int,
            color: int, data: list, size_line: int
        ) -> None:
    '''
    Draw a rectangle in an image
    '''
    for i in range(int(width)):
        for j in range(int(height)):
            put_pixel(data, x + i, y + j, color, size_line)


def draw_rectangle_window(
            vars: Vars, x: int, y: int,
            width: int, height: int,
            color: int
        ) -> None:
    '''
    Draw a rectangle in an image
    '''
    for i in range(int(width)):
        for j in range(int(height)):
            vars.mlx.mlx_pixel_put(
                vars.mlx_ptr, vars.win_ptr, x + i, y + j, color
            )


def draw_borders(vars: Vars) -> None:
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
    num = vars.maze[y][x]
    temp_num = bin(int(num, 16))[2:]
    bin_num = "0" * (4 - len(temp_num)) + temp_num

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
    cond1 = x + 1 < vars.configs["WIDTH"] and x + 1 >= 0
    cond2 = y + 1 < vars.configs["HEIGHT"] and y + 1 >= 0
    if cond1 and cond2:
        num = vars.maze[y + 1][x + 1]
        temp_num = bin(int(num, 16))[2:]
        bin_num = "0" * (4 - len(temp_num)) + temp_num
        if bin_num[0] == "1" and bin_num[3] == "1":
            draw_rectangle(
                (x + 1) * vars.cell_width,
                (y + 1) * vars.cell_width,
                vars.border, vars.border, vars.colors["walls"],
                vars.data, vars.size_line
            )

    # Bottom Left
    cond1 = x - 1 < vars.configs["WIDTH"] and x - 1 >= 0
    cond2 = y + 1 < vars.configs["HEIGHT"] and y + 1 >= 0
    if cond1 and cond2:
        num = vars.maze[y + 1][x - 1]
        temp_num = bin(int(num, 16))[2:]
        bin_num = "0" * (4 - len(temp_num)) + temp_num
        if bin_num[2] == "1" and bin_num[3] == "1":
            draw_rectangle(
                x * vars.cell_width + vars.border,
                (y + 1) * vars.cell_width,
                vars.border, vars.border, vars.colors["walls"],
                vars.data, vars.size_line
            )

    # Top Left
    cond1 = x - 1 < vars.configs["WIDTH"] and x - 1 >= 0
    cond2 = y - 1 < vars.configs["HEIGHT"] and y - 1 >= 0
    if cond1 and cond2:
        num = vars.maze[y - 1][x - 1]
        temp_num = bin(int(num, 16))[2:]
        bin_num = "0" * (4 - len(temp_num)) + temp_num
        if bin_num[2] == "1" and bin_num[1] == "1":
            draw_rectangle(
                x * vars.cell_width + vars.border,
                y * vars.cell_width + vars.border,
                vars.border, vars.border, vars.colors["walls"],
                vars.data, vars.size_line
            )

    # Top Right
    cond1 = x + 1 < vars.configs["WIDTH"] and x + 1 >= 0
    cond2 = y - 1 < vars.configs["HEIGHT"] and y - 1 >= 0
    if cond1 and cond2:
        num = vars.maze[y - 1][x + 1]
        temp_num = bin(int(num, 16))[2:]
        bin_num = "0" * (4 - len(temp_num)) + temp_num
        if bin_num[0] == "1" and bin_num[1] == "1":
            draw_rectangle(
                (x + 1) * vars.cell_width,
                y * vars.cell_width + vars.border,
                vars.border, vars.border, vars.colors["walls"],
                vars.data, vars.size_line
            )


def draw_cell(vars: Vars, x: int, y: int, path_color=None) -> None:
    '''
    Draw a cell color and her walls in the maze
    '''
    color = 0x000000
    if (x, y) == vars.configs["ENTRY"]:
        color = vars.colors["entry"]
    elif (x, y) == vars.configs["EXIT"]:
        color = vars.colors["exit"]
    elif (x, y) in vars.path and not vars.is_hidden:
        color = vars.colors["path"]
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


def write_choices(vars: Vars) -> None:
    '''
    Write all the possible choices
    '''
    line = 20
    start_x = vars.win_width // 2 - 357
    start_y = (vars.win_height + vars.img_height) // 2 - 50
    choices = [
        "=== A-Maze-ing ===",
        "Re-generate a new maze",
        "Show/Hide path from entry to exit",
        "Rotate maze colors",
        "Quit"
    ]

    if vars.img_ptr_choice is not None:
        vars.mlx.mlx_destroy_image(
            vars.mlx_ptr, vars.img_ptr_choice
        )

    if vars.choice != 0:
        vars.img_ptr_choice = vars.mlx.mlx_new_image(
                vars.mlx_ptr, 350, line
            )

        data, bpp, size_line, format = (
                vars.mlx.mlx_get_data_addr(vars.img_ptr_choice)
            )

        draw_rectangle(
                0, 0, 350, line,
                0xFFFFFF, data, size_line
            )

        vars.mlx.mlx_put_image_to_window(
                vars.mlx_ptr, vars.win_ptr,
                vars.img_ptr_choice,
                start_x - 10, start_y + vars.choice * line
            )

    for k in range(len(choices)):
        color = 0xFFFFFF
        if vars.choice == k and k != 0:
            color = 0x000000

        temp_x, temp_y = 0, 0
        if k == 0:
            temp_x, temp_y = 75, 10
        vars.mlx.mlx_string_put(
            vars.mlx_ptr, vars.win_ptr,
            start_x + temp_x, start_y + k * line - temp_y,
            color, choices[k]
        )

    img = vars.mlx.mlx_new_image(
        vars.mlx_ptr, 3, line * (len(choices) + 2)
    )

    data, bpp, size_line, format = (
                vars.mlx.mlx_get_data_addr(img)
            )

    draw_rectangle(
        0, 0, 3, line * (len(choices) + 2),
        0xFFFFFF, data, size_line
    )

    vars.mlx.mlx_put_image_to_window(
            vars.mlx_ptr, vars.win_ptr,
            img,
            start_x + 357, start_y - line
        )

    vars.mlx.mlx_string_put(
        vars.mlx_ptr, vars.win_ptr, start_x + 375, start_y,
        0xFFFFFF, "Shortest path"
    )


def draw_maze(vars: Vars) -> None:
    '''
    Draw the maze inside the window
    '''
    if vars.img_ptr is not None:
        vars.mlx.mlx_destroy_image(vars.mlx_ptr, vars.img_ptr)

    vars.mlx.mlx_clear_window(vars.mlx_ptr, vars.win_ptr)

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

    # Write some informations
    write_choices(vars)

    vars.mlx.mlx_put_image_to_window(
                vars.mlx_ptr, vars.win_ptr, vars.img_ptr,
                vars.start_x, vars.start_y
            )
