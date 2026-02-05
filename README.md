*This project has been created as part of the 42 curriculum by crappo, zqian.*

# A-Maze-ing

## Table of Contents
1. [Description](#description)
2. [Algorithms](#algorithms)
3. [Instructions](#instructions)
    - [Prerequisites](#prerequisites)
    - [Installation](#installation)
    - [Usage](#usage)
    - [Configuration File Format](#configuration-file-format)
    - [Development & Debugging](#development--debugging)
4. [Project Management](#project-management)
    - [Team Roles](#team-roles)
    - [Timeline](#timeline)
    - [Retrospective](#retrospective)
    - [Tools Used](#tools-used)
5. [Bonus Features](#bonus-features)
6. [Code Reusability & Packaging (.whl)](#code-reusability--packaging-whl)
    - [Configuration](#configuration)
    - [Building & Installation](#building--installation)
    - [Usage as a Library](#usage-as-a-library)
7. [AI Usage](#ai-usage)
8. [Resources](#resources)
9. [Installation MLX (School 42)](#installation-mlx-school-42)

<br>

---

## <span style="color: #2E86C1;">Description</span>

The **A-Maze-ing** project is a Python-based maze generator and solver. The goal of this project is to explore algorithmic complexity and procedural content generation by implementing maze generation algorithms such as Prim's, Kruskal's, or DFS Backtracking.

This tool allows users to:
- Generate perfect and imperfect mazes using a configuration file.
- Visualize the generation process and the resulting maze.
- Solve the maze and display the shortest path.
- Export the maze structure to a file.

It serves as a playground for understanding graph theory concepts, spanning trees, and efficient pathfinding.

<br>
<div align="right">
  <a href="#table-of-contents"><b>↑ Top</b></a>
  &nbsp;|&nbsp;
  <a href="#algorithms"><b>Next: Algorithms →</b></a>
</div>

---

## <span style="color: #2E86C1;">Algorithms</span>

This project implements three distinct maze generation algorithms, allowing for a variety of maze structures and generation visuals.

| Algorithm | How it works | Why chosen |
| :--- | :--- | :--- |
| **DFS's Algorithm** | Starts at a random cell and wanders as far as possible. Backtracks at dead ends. | The **gold standard** for perfect mazes. Classic, efficient, creates long winding corridors. A must-know base. |
| **Prim's Algorithm** | Expands from a starting cell by picking random walls from a "frontier" set. | Simulates **human decision** at every step. Spreads evenly, creating an organic texture with short cul-de-sacs. |
| **Kruskal's Algorithm** | Randomly removes walls connecting disjoint sets (Union-Find). | **Atypical & Non-linear**. Creates a unique visual spectacle as disconnected segments merge into one. |

<br>
<div align="right">
  <a href="#table-of-contents"><b>↑ Top</b></a>
  &nbsp;|&nbsp;
  <a href="#instructions"><b>Next: Instructions →</b></a>
</div>

---

## <span style="color: #2E86C1;">Instructions</span>

### Prerequisites
- **Python 3.10** or later.
- A virtual environment (recommended).

### Installation

To set up the project environment and install dependencies:

```bash
make install
```

This command uses `unzip` (or the configured package manager) to install the necessary requirements.
- mazegen-1.0.0-py3-none-any.whl
- mlx-2.2-py3-ubuntu-any.whl

### Usage

To generate a maze, run the main program with a configuration file:

```bash
make run
# or manually:
python3 a_maze_ing.py config.txt
```

The configuration file (e.g., `config.txt`) defines parameters such as width, height, entry/exit points, and the output filename.

### Configuration File Format

The configuration file controls the maze generation parameters.

#### Mandatory Keys

| Key | Description | Example |
| :--- | :--- | :--- |
| `WIDTH` | Maze width (number of cells) | `WIDTH=20` |
| `HEIGHT` | Maze height | `HEIGHT=15` |
| `ENTRY` | Entry coordinates (x,y) | `ENTRY=0,0` |
| `EXIT` | Exit coordinates (x,y) | `EXIT=19,14` |
| `OUTPUT_FILE` | Output filename | `OUTPUT_FILE=maze.txt` |
| `PERFECT` | Generates a perfect maze | `PERFECT=True` |
| `ALGORITHM` | (Optional) Algorithm to use | `ALGORITHM=prim` |
| `SEED` | (Optional) Random seed | `SEED=None` |

#### Example

```ini
WIDTH=27
HEIGHT=59
ENTRY=26,58
EXIT=0,0
OUTPUT_FILE=maze.txt
PERFECT=True/False
ALGORITHM=dfs/prim/kruskal
SEED=None/int fixed seed
```

### Development & Debugging

- **Debug Mode**: Run with Python's built-in debugger.

```bash
make debug
```

- **Linting**: Check code quality with `flake8` and types with `mypy`.

```bash
make lint
# For stricter checks:
make lint-strict
```

- **Clean**: Remove temporary files and caches (`__pycache__`, `.mypy_cache`).

```bash
make clean
```

<br>
<div align="right">
  <a href="#table-of-contents"><b>↑ Top</b></a>
  &nbsp;|&nbsp;
  <a href="#project-management"><b>Next: Project Management →</b></a>
</div>

---

## <span style="color: #2E86C1;">Project Management</span>

### Team Roles

| Member | Roles & Responsibilities |
| :--- | :--- |
| **crappo** | Parsing, DFS Algorithm, MLX (Visualization), solve maze |
| **zqian** | Prim's Algorithm, Kruskal's Algorithm, Perfect Maze Logic, Packaging (.whl) |

### Timeline

| Dates | Phase | Details |
| :--- | :--- | :--- |
| **Jan 26 - Feb 01** | **Research & Init** | Task distribution. crappo (trained) started fast. zqian (learning) built initial codes. |
| **Feb 02 - Feb 03** | **Assembly** | Assembling codes, fixing errors, implementing missing logic. |
| **Feb 03 - Feb 04** | **Finalization** | Global testing, creating wheel package, finalizing documentation. |

<p align="center">
  <img src="./assets/projet management.png" alt="Gradient Path" width="700"/>
</p>
### Retrospective

| Category | Details |
| :--- | :--- |
| **Worked Well** | High availability for fluid communication. <br> Technical gap fostered strong peer-to-peer learning. |
| **To Improve** | Git usage for better collaboration integration. |

### Tools Used

| Tool | Purpose |
| :--- | :--- |
| **GitHub** | Version Control |
| **VSCode** | IDE |

<br>
<div align="right">
  <a href="#table-of-contents"><b>↑ Top</b></a>
  &nbsp;|&nbsp;
  <a href="#bonus-features"><b>Next: Bonus Features →</b></a>
</div>

---

## <span style="color: #2E86C1;">Bonus Features</span>

We implemented **5 extra features** to push the project further:

### <span style="color: #70f1eaff;">1. Multiple Generation Algorithms</span>
We didn't settle for just one. The project features **three distinct algorithms**, allowing users to compare different maze textures and generation strategies:

| Algorithm | Visual Style | Path Characteristic |
| :--- | :--- | :--- |
| **DFS's** | "River-like", long winding corridors | Long paths, few dead ends. |
| **Prim's** | "Organic", radiating bloom | Short cul-de-sacs, many branches. |
| **Kruskal's** | "Chaotic", merging patterns | Unpredictable structure, often shorter paths. |

### <span style="color: #70f1eaff;">2. Gradient Path Coloring</span>
Instead of a flat color, the solution path is rendered with a **beautiful gradient** that shifts from the entry to the exit. This visual effect highlights the length and complexity of the path.

<p align="center">
  <img src="./assets/Gradient Path Coloring.png" alt="Gradient Path" width="400"/>
</p>

### <span style="color: #70f1eaff;">3. Interactive Menu with Cursor</span>
We developed a custom **interactive graphical menu**. Users can navigate options using the arrow keys and select actions with `Enter`, offering a much smoother user experience than standard key bindings.

<p align="center">
  <img src="./assets/Interactive Menu with Cursor.png" alt="Interactive Menu" width="400"/>
</p>

### <span style="color: #70f1eaff;">4. Dynamic Path Animation</span>
We implemented a **real-time animation** of the pathfinding process. Instead of instantly showing the solution, the user can watch the algorithm explore the maze and draw the path step-by-step, making the solving process visually engaging.

<p align="center">
  <img src="./assets/Dynamic Path Animation.gif" alt="Dynamic Path Animation" width="400"/>
</p>

### <span style="color: #70f1eaff;">5. Secondary Paths Visualization</span>
We don't limit the view to just the shortest path. The application can also display **alternative routes** connecting the entry and exit. This provides a fuller picture of the maze's connectivity and shows that multiple solutions often exist.

<p align="center">
  <img src="./assets/Secondary-Paths-Visualization.gif" alt="Secondary Paths Visualization" width="400"/>
</p>

<br>
<div align="right">
  <a href="#table-of-contents"><b>↑ Top</b></a>
  &nbsp;|&nbsp;
  <a href="#code-reusability--packaging-whl"><b>Next: Code Reusability & Packaging (.whl) →</b></a>
</div>

---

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
  &nbsp;|&nbsp;
  <a href="#ai-usage"><b>Next: AI Usage →</b></a>
</div>

---

## <span style="color: #2E86C1;">AI Usage</span>

Artificial Intelligence was used as a supportive tool for:

| Usage Type | Details |
| :--- | :--- |
| **Concept Clarification** | Explaining Python concepts that were not yet fully mastered. |
| **Algorithm Assistance** | Conceptual help to understand intricate maze generation algorithms. |
| **Architecture** | Designing project structure and separation of responsibilities. |
| **Reflection** | Acting as a sounding board to refine ideas and approaches. |

<br>
<div align="right">
  <a href="#table-of-contents"><b>↑ Top</b></a>
  &nbsp;|&nbsp;
  <a href="#resources"><b>Next: Resources →</b></a>
</div>

---

## <span style="color: #2E86C1;">Resources</span>

- **Maze Generation Algorithms**:
  - [Maze Generation (Wikipedia)](https://en.wikipedia.org/wiki/Maze_generation_algorithm)
  - [Jamis Buck's Maze Algorithms](https://weblog.jamisbuck.org/2011/2/7/maze-generation-algorithm-recap)

- **Python Tools**:
  - [PEP 8 -- Style Guide](https://peps.python.org/pep-0008/)
  - [mypy Documentation](https://mypy.readthedocs.io/en/stable/)
  - [Flake8 Documentation](https://flake8.pycqa.org/en/latest/)

- **Python Packaging**:
  - [Packaging Projects Tutorial](https://packaging.python.org/en/latest/tutorials/packaging-projects/)
  - [Managing Dependencies](https://packaging.python.org/en/latest/tutorials/managing-dependencies/)
  - [venv (Virtual Environments)](https://docs.python.org/3/library/venv.html)
  - [Installing Packages](https://packaging.python.org/en/latest/tutorials/installing-packages/)
  - [Python Packaging User Guide](https://packaging.python.org/en/latest/)

- **AI & Learning**:
  - [Prompt Engineering Guide](https://www.promptingguide.ai/)

- **Video Resources**:
  - [Maze Geration Prim's Algorithm](https://www.youtube.com/shorts/ut6Udughja4)
  - [Maze Geration Kruskal's Algorithm](https://www.youtube.com/shorts/izgJfxOoKEw)
  - [Maze Prim's Algorithm](https://www.youtube.com/shorts/GHQ4fjPCVLI)
  - [Maze Generation Demo](https://www.youtube.com/watch?v=d5yzKkG1n1U)
  - [Maze Kruskal's Algorithm](https://www.youtube.com/shorts/JRz1mibKivw)
  - [Maze solving Algorithm w/Kruskal Maze](https://www.youtube.com/shorts/_rxBIlhDZPs)

<br>
<div align="right">
  <a href="#table-of-contents"><b>↑ Top</b></a>
  &nbsp;|&nbsp;
  <a href="#installation-mlx-school-42"><b>Next: Installation MLX (School 42) →</b></a>
</div>

---

## <span style="color: #2E86C1;">Installation MLX (School 42)</span>

This section explains how to manually install MLX on school computers. The `.whl` file provided in the subject is sometimes incomplete (missing `keysystem`), requiring a manual rebuild and dependencies installation.

<details>
<summary><b>Click to show detailed installation steps</b></summary>

```bash
ROOT=$(pwd)
# Root path

BUILD_DIR=$ROOT/build_mlx
# Build working directory

PREFIX=$BUILD_DIR/local_libs
# Installation path

mkdir -p $BUILD_DIR
mkdir -p $PREFIX
# Create directories

########################
# CRITICAL ENV VARS
########################

export PKG_CONFIG_PATH="$PREFIX/lib/pkgconfig:$PKG_CONFIG_PATH"
# Tells pkg-config where to find .pc files for locally installed libraries
# Useful during ./configure to correctly detect dependencies

export CPATH="$PREFIX/include:$CPATH"
# Tells the compiler (gcc / clang) where to look for header files (.h)
# Without this, it searches only in /usr/include

export LIBRARY_PATH="$PREFIX/lib:$LIBRARY_PATH"
# Tells the linker where to find libraries during final compilation
# Otherwise it searches only in /usr/lib

export LD_LIBRARY_PATH="$PREFIX/lib:$LD_LIBRARY_PATH"
# Tells the system where to find dynamic libraries at runtime
# Otherwise the program might crash with "libXXX.so not found"

########################
# DOWNLOAD
########################

cd $BUILD_DIR

wget https://cdn.intra.42.fr/document/document/43952/mlx_CLXV-2.2.tgz
tar xvf mlx_CLXV-2.2.tgz

wget http://deb.debian.org/debian/pool/main/x/xcb-util-keysyms/xcb-util-keysyms_0.4.1.orig.tar.xz
tar xvf xcb-util-keysyms_0.4.1.orig.tar.xz

########################
# BUILD XCB
########################

cd xcb-util-keysyms-0.4.1
./configure --prefix=$PREFIX
make
make install

########################
# BUILD MLX
########################

cd ../mlx_CLXV
./configure.sh
make

########################
# INSTALL WHEEL
########################

cd ..
mv mlx_CLXV/mlx-2.2-py3-none-any.whl .
python3 -m pip install mlx-2.2-py3-none-any.whl
```

</details>

<br>
<div align="right">
  <a href="#table-of-contents"><b>↑ Top</b></a>
</div>