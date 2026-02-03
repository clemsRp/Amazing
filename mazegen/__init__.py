"""
mazegen - A Python maze generator module

This module provides the MazeGenerator class for creating configurable mazes.
"""
from .generate_maze import MazeGenerator
from .solve_maze import get_shortest_path

__all__ = ["MazeGenerator", "get_shortest_path"]
__version__ = "1.0.0"
