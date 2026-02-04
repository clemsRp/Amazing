#!/usr/bin/env python3

from typing import Tuple, List


def hex_to_rgb(color: int) -> Tuple[int, int, int]:
    '''
    Return the hexa value converted in RGB
    '''
    r: int = (color >> 16) & 0xFF
    g: int = (color >> 8) & 0xFF
    b: int = color & 0xFF
    return r, g, b


def rgb_to_hex(r: int, g: int, b: int) -> int:
    '''
    Return the RGB values converted in hexa
    '''
    return (r << 16) | (g << 8) | b


def generate_gradient(
            start_color: int, end_color: int, steps: int
        ) -> List[int]:
    '''
    Return the consecutives colors for the path to make a gradient
    '''
    start_r: int
    start_g: int
    start_b: int

    end_r: int
    end_g: int
    end_b: int

    start_r, start_g, start_b = hex_to_rgb(start_color)
    end_r, end_g, end_b = hex_to_rgb(end_color)

    gradient: List[int] = []

    for i in range(steps):
        t: float = i / (steps - 1)  # valeur entre 0 et 1

        r: int = int(start_r + (end_r - start_r) * t)
        g: int = int(start_g + (end_g - start_g) * t)
        b: int = int(start_b + (end_b - start_b) * t)

        gradient.append(rgb_to_hex(r, g, b))

    return gradient
