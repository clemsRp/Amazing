#!/usr/bin/env python3

import mlx as m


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


def draw_borders(
            img_width: int, img_height: int, border: int,
            data: list, size_line: int, color: int
        ) -> None:
    '''
    Draw all the four external borders
    '''
    # North
    draw_rectangle(
            0, 0, img_width + 2 * border, border, color, data, size_line
        )

    # West
    draw_rectangle(
            0, 0, border, img_height + 2 * border, color, data, size_line
        )

    # South
    draw_rectangle(
            0, img_height + border, img_width + 2 * border,
            border, color, data, size_line
        )

    # East
    draw_rectangle(
            img_width + border, 0, border, img_height + 2 * border,
            color, data, size_line
        )


def draw_cell(
            configs: dict, maze: list, path: list, colors: dict,
            x: int, y: int, cell_width: int, data: list, size_line: int
        ) -> None:
    '''
    Draw a cell color depending on her position in the maze
    '''
    # Get the cell color depending of her position in the maze
    color = 0x000000
    if (x, y) == configs["ENTRY"]:
        color = colors["entry"]
    elif (x, y) == configs["EXIT"]:
        color = colors["exit"]
    elif (x, y) in path:
        color = colors["path"]
    elif maze[y][x] == "F":
        color = colors["isolate"]

    # Draw a cell
    border = int(cell_width * 10 / 100)
    draw_rectangle(
        x * cell_width + border, y * cell_width + border,
        cell_width, cell_width, color, data, size_line
    )


def draw_wall(
            configs: dict, maze: list, path: list, x: int, y: int,
            cell_width: int, data: list, size_line: int, color: int
        ) -> None:
    '''
    Draw the walls around a cell
    '''
    border = int(cell_width * 10 / 100)

    temp_num = bin(int(maze[y][x], 16))[2:]
    bin_num = "0" * (4 - len(temp_num)) + temp_num

    # West wall
    if bin_num[0] == "1":
        draw_rectangle(
            x * cell_width + border, y * cell_width, border,
            cell_width + 2 * border, color, data, size_line
        )

    # South wall
    if bin_num[1] == "1":
        draw_rectangle(
            x * cell_width, (y + 1) * cell_width,
            cell_width + 2 * border, border, color, data, size_line
        )

    # East wall
    if bin_num[2] == "1":
        draw_rectangle(
            (x + 1) * cell_width, y * cell_width, border,
            cell_width + 2 * border, color, data, size_line
        )

    # North wall
    if bin_num[3] == "1":
        draw_rectangle(
            x * cell_width, y * cell_width + border, cell_width + 2 * border,
            border, color, data, size_line
        )


def write_choices(
            mlx: m.Mlx, mlx_ptr: int, win_ptr: int,
            start_x: int, start_y: int, choice: str
        ) -> None:
    '''
    Write the multiple choices
    '''
    line = 20
    mlx.mlx_string_put(
            mlx_ptr, win_ptr, start_x, start_y, 0xFFFFFF,
            "=== A-Maze-ing ==="
        )
    mlx.mlx_string_put(
            mlx_ptr, win_ptr, start_x, start_y + line, 0xFFFFFF,
            "1. Re-generate a new maze"
        )
    mlx.mlx_string_put(
            mlx_ptr, win_ptr, start_x, start_y + 2 * line, 0xFFFFFF,
            "2. Show/Hide path from entry to exit"
        )
    mlx.mlx_string_put(
            mlx_ptr, win_ptr, start_x, start_y + 3 * line, 0xFFFFFF,
            "3. Rotate maze colors"
        )
    mlx.mlx_string_put(
            mlx_ptr, win_ptr, start_x, start_y + 4 * line, 0xFFFFFF,
            "4. Quit"
        )
    mlx.mlx_string_put(
            mlx_ptr, win_ptr, start_x, start_y + 5 * line, 0xFFFFFF,
            "Choice ? (1-4): "
        )
    mlx.mlx_string_put(
            mlx_ptr, win_ptr, start_x + 155, start_y + 5 * line, 0xFFFFFF,
            choice
        )


def draw_maze(
            configs: dict, path: list, maze: list, colors: dict,
            mlx: m.Mlx, mlx_ptr: int, win_ptr: int,
            win_width: int, win_height: int, choice: str
        ) -> None:
    '''
    Draw the maze in the given window
    '''
    # Base variables
    cell_width = int(1700 / max([configs["WIDTH"], configs["HEIGHT"]]))
    border = int(cell_width * 10 / 100)

    img_width = configs["WIDTH"] * cell_width
    img_height = configs["HEIGHT"] * cell_width

    start_x, start_y = int(1920 - img_width / 2), 0

    img_ptr = mlx.mlx_new_image(
            mlx_ptr, img_width + 2 * border, img_height + 2 * border
        )

    data, bpp, size_line, fmt = mlx.mlx_get_data_addr(img_ptr)

    # Draw the external borders
    draw_borders(
            img_width, img_height, border, data, size_line, colors["walls"]
        )

    # Draw the cell colors
    for y in range(len(maze)):
        for x in range(len(maze[y])):
            draw_cell(
                configs, maze, path, colors, x, y, cell_width, data, size_line
            )

    # Draw the cell walls
    for y in range(len(maze)):
        for x in range(len(maze[y])):
            draw_wall(
                configs, maze, path, x, y,
                cell_width, data, size_line, colors["walls"]
            )

    # Write some informations
    write_choices(
            mlx, mlx_ptr, win_ptr, win_width // 2 - 150,
            (win_height + img_height) // 2 - 65,
            choice
        )

    mlx.mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, start_x, start_y)
