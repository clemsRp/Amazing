#!/usr/bin/env python3


class Graph:

    def __init__(self) -> None:
        '''
        Initialize the graph class
        '''
        self.graph: dict = {}
        self.not_visited: list = []

    def add_node(self, x: int, y: int, num: str) -> None:
        '''
        Add a node and it's neighbours to the graph
        '''
        self.not_visited.append((x, y))
        temp_num: str = bin(int(num, 16))[2:]
        bin_num: str = "0" * (4 - len(temp_num)) + temp_num

        neighbours = []
        if bin_num[0] == "0":
            neighbours.append((x - 1, y))
        if bin_num[1] == "0":
            neighbours.append((x, y + 1))
        if bin_num[2] == "0":
            neighbours.append((x + 1, y))
        if bin_num[3] == "0":
            neighbours.append((x, y - 1))

        self.graph[(x, y)] = neighbours

    def get_graph(self) -> dict:
        '''
        Return the 'final' graph
        '''
        return self.graph

    def get_not_visited(self) -> list:
        '''
        Return the list of the 'not_visited' nodes
        '''
        return self.not_visited


def init_tab(nodes: list) -> dict:
    '''
    Return the starting tab for the dijkstra algorithme
    '''
    res: dict = {}

    for node in nodes:
        res[node] = {
            "distance": float("inf"),
            "from": None
        }

    return res


def update_tab(
            graph: dict, not_visited: list, tab: dict, current: tuple
        ) -> tuple:
    '''
    Update the tab and return the new current node
    '''
    # Update the distances
    for n in graph[current]:
        if n in not_visited:
            new_dist: int = tab[current]["distance"] + 1
            if new_dist < tab[n]["distance"]:
                tab[n]["distance"] = new_dist
                tab[n]["from"] = current

    if current in not_visited:
        not_visited.remove(current)

    # Find the next node
    new_current: tuple = ()
    mini_dist: int | float = float("inf")
    for node in not_visited:
        if tab[node]["distance"] < mini_dist:
            mini_dist = tab[node]["distance"]
            new_current = node

    return new_current


def get_path(tab: dict, entry: tuple, exit: tuple) -> list:
    '''
    Return the node path
    '''
    rev_path: list = []
    current: tuple = exit
    while current != entry:
        rev_path.append(current)
        current = tab[current]["from"]
    rev_path.append(current)
    return rev_path[::-1]


def convert_path(path: list) -> str:
    '''
    Convert the node path to a direction path
    '''
    res: str = ""
    for k in range(len(path) - 1):
        start, end = path[k], path[k + 1]
        if end[0] == start[0] + 1:
            res += "E"
        elif end[0] == start[0] - 1:
            res += "W"
        elif end[1] == start[1] + 1:
            res += "S"
        else:
            res += "N"

    return res


def get_shortest_path(configs: dict, maze: list) -> tuple:
    '''
    Return the shortest path to solve the graph
    '''
    # Init graph
    g: Graph = Graph()
    for y in range(len(maze)):
        for x in range(len(maze[y])):
            g.add_node(x, y, maze[y][x])

    # Init the variables
    graph: dict = g.get_graph()
    not_visited: list = g.get_not_visited()
    tab: dict = init_tab(not_visited)
    tab[configs["ENTRY"]] = {
        "distance": 0,
        "from": configs["ENTRY"]
    }

    # Execute the dijkstra algorithm
    current: tuple = configs["ENTRY"]
    while configs["EXIT"] in not_visited:
        current = update_tab(graph, not_visited, tab, current)

    # Get the shortest path
    path: list = get_path(tab, configs["ENTRY"], configs["EXIT"])
    shortest: str = convert_path(path)

    return (shortest, path)
