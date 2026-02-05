*This project has been created as part of the 42 curriculum by crappo, zqian.*

## <span style="color: #2E86C1;">Code Reusability & Packaging (.whl)</span>

The maze generation logic is encapsulated in a standalone module named `mazegen`.

### Configuration

| File | Purpose |
| :--- | :--- |
| **`pyproject.toml`** | Defines build system (`setuptools`, `wheel`) and metadata. |
| **`__init__.py`** | Exposes `MazeGenerator` and `get_shortest_path` for clean API. |

### Building & Installation

To create and install the package:

```bash
# 1. Build
pip install build
python3 -m build

# 2. Install
pip install dist/mazegen-1.0.0-py3-none-any.whl
```

### Usage as a Library

```python
from mazegen import MazeGenerator

# 1. Define configuration
config = {
    "WIDTH": 20, "HEIGHT": 15,
    "ENTRY": (0, 0), "EXIT": (19, 14),
    "PERFECT": True, "ALGORITHM": "dfs",
    "SEED": 42
}

# 2. Instantiate and generate
generator = MazeGenerator(config)
maze = generator.generate_maze()
```

### Accessing Structure & Solution
```python
# configs = dict OR get_configs(filename)

# Init Generator
generator = MazeGenerator(configs)

# Get maze
maze = generator.generate_maze()

# Get shortest path and path
shortest_path, path = get_shortest_path(configs, maze)

print(shortest_path)
# Output: SEWNEEN...

print(path)
# Output:[(0, 0), (1, 0), ...]
```

<br>
<div align="right">
  <a href="#table-of-contents"><b>↑ Top</b></a>
</div>
