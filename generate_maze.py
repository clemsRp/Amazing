#!/usr/bin/env python3

def generate_graph(configs: dict) -> list:
    '''
    Return the generated maze
    '''
    maze = [
        ["B", "D", "1", "3", "9", "3"],
        ["A", "9", "2", "C", "6", "A"],
        ["C", "2", "A", "D", "1", "2"],
        ["D", "6", "C", "5", "6", "E"]
    ]

    return maze
