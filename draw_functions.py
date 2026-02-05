#!/usr/bin/env python3

from typing import Union, List


def put_pixel(
            data: Union[memoryview, bytearray, List[int]],
            x: int, y: int, color: int,
            size_line: int
        ) -> None:
    '''
    Change the color of a pixel in an image at (x, y)
    '''
    index: int = y * size_line + x * 4
    # Modifiy the RGBA values of a pixel
    data[index] = color & 0xFF
    data[index + 1] = (color >> 8) & 0xFF
    data[index + 2] = (color >> 16) & 0xFF
    data[index + 3] = 255


def draw_rectangle(
            x: int, y: int, width: int, height: int,
            color: int, data: Union[memoryview, bytearray, List[int]],
            size_line: int
        ) -> None:
    '''
    Draw a rectangle in an image
    '''
    for i in range(int(width)):
        for j in range(int(height)):
            put_pixel(data, x + i, y + j, color, size_line)
