*This project has been created as part of the 42 curriculum by crappo, zqian.*

# A-Maze-ing

## Description

A-Maze-ing is a Python-based maze generator that creates configurable mazes with customizable parameters. The project generates both perfect mazes (with a single path between entrance and exit) and imperfect mazes, featuring visual representation and an exportable hexadecimal format.

>The maze generator includes:
>- Configurable maze dimensions and parameters via text file
>- Random generation with reproducible seeds
>- Visual display with customizable colors
>- Interactive features (path display, color changes, regeneration)
>- A hidden "42" pattern drawn by closed cells
>- Exportable maze data in hexadecimal format
>- Reusable maze generation module packaged as a pip-installable library

## Instructions

### Installation

1. Install dependencies:
```bash
make install
```

Or manually:
```bash
pip install -r requirements.txt
```

### Usage

Run the maze generator with a configuration file:
```bash
python3 a_maze_ing.py config.txt
```

Or use the Makefile:
```bash
make run
```

### Makefile Commands

- `make install` - Install project dependencies
- `make run` - Execute the main script
- `make debug` - Run in debug mode with pdb
- `make clean` - Remove temporary files and caches
- `make lint` - Check code quality with flake8 and mypy
- `make lint-strict` - Strict code quality checks

### Configuration File Format

The configuration file uses `KEY=VALUE` pairs, one per line. Lines starting with `#` are comments.

**Mandatory keys:**

| Key | Description | Example |
|-----|-------------|---------|
| `WIDTH` | Maze width (number of cells) | `WIDTH=20` |
| `HEIGHT` | Maze height (number of cells) | `HEIGHT=15` |
| `ENTRY` | Entry coordinates (x,y) | `ENTRY=0,0` |
| `EXIT` | Exit coordinates (x,y) | `EXIT=19,14` |
| `OUTPUT_FILE` | Output filename | `OUTPUT_FILE=maze.txt` |
| `PERFECT` | Generate perfect maze? | `PERFECT=True` |

**Optional keys:**

| Key | Description | Example |
|-----|-------------|---------|
| `SEED` | Random seed for reproducibility | `SEED=42` |
| `ALGORITHM` | Generation algorithm | `ALGORITHM=dfs` |

**Example configuration file:**
```
# Maze configuration
WIDTH=30
HEIGHT=20
ENTRY=0,0
EXIT=29,19
OUTPUT_FILE=maze.txt
PERFECT=True
SEED=12345
```

### Interactive Controls

To chose what move the user want to do, we move the cursor using the arrows:
- `←` and `↑` to go up
- `→` and `↓` to go down
- Press `ENTER` to validate your choice

## Maze Generation Algorithm

### Algorithm Choice: Recursive Backtracking (DFS)

This project uses the **Recursive Backtracking** algorithm, also known as Depth-First Search (DFS) maze generation.

### Why This Algorithm?

1. **Perfect maze guarantee** - Naturally creates mazes with exactly one path between any two points
2. **Simplicity and reliability** - Straightforward implementation with predictable behavior
3. **Good visual quality** - Creates long, winding corridors that are interesting to solve
4. **Memory efficiency** - Uses a stack-based approach that scales well instead of using recursivity
5. **Compatibility** - Easy to modify for non-perfect mazes by adding extra paths

### How It Works

1. Start at the first cell (0, 0), mark it as visited and current, and init stack with this cell
2. While stack isn't empty:
   - Add all the current cell unvisited neighbours in a random order in the stack
   - Remove the wall between current cell and the cell at the top of the stack
   - Note this cell as visited and as current cell

## Output File Format

The maze is encoded in hexadecimal format where each cell is represented by a single hex digit (0-F) encoding its walls:

**Wall encoding (bitwise):**
- Bit 0 (LSB): North wall
- Bit 1: East wall
- Bit 2: South wall
- Bit 3: West wall

A bit set to `1` means the wall is closed, `0` means open.

**Examples:**
- `3` (binary `0011`) = North and East walls closed
- `A` (binary `1010`) = East and West walls closed
- `F` (binary `1111`) = All walls closed

**File structure:**
```
[Hexadecimal maze data, one row per line]

[empty line]
entry_x,entry_y
exit_x,exit_y
[solution path using N,E,S,W]
```

## Reusable Module

### Installation

The maze generator is packaged as a pip-installable module:
```bash
pip install mazegen-1.0.0-py3-none-any.whl
```

### Usage Example
```python
from mazegen import MazeGenerator

# Create a maze generator
generator = MazeGenerator(width=20, height=15, seed=42)

# Generate a perfect maze
maze = generator.generate(perfect=True)

# Get the maze structure
structure = maze.get_structure()  # Returns 2D array of cells

# Get entry and exit
entry = maze.get_entry()  # Returns (x, y)
exit = maze.get_exit()    # Returns (x, y)

# Get the solution path
solution = maze.get_solution()  # Returns "NNEESSWW..." string

# Export to hex format
hex_data = maze.to_hex_format()
```

### Building the Package

To rebuild the package from source:
```bash
# Install build tools
pip install build

# Build the package
python -m build

# The .whl file will be in the dist/ directory
```

## Resources

### Classic References
- [Maze Generation Algorithms](https://en.wikipedia.org/wiki/Maze_generation_algorithm) - Wikipedia overview
- [Jamis Buck's Maze Algorithms](https://weblog.jamisbuck.org/2011/2/7/maze-generation-algorithm-recap) - Comprehensive guide to maze algorithms
- [Think Labyrinth: Maze Algorithms](http://www.astrolog.org/labyrnth/algrithm.htm) - Detailed algorithm explanations
- [Python MLX Documentation](https://harm-smits.github.io/42docs/libs/minilibx) - MiniLibX library reference

### AI Usage

AI tools were used in this project for the following purposes:

**Tasks where AI was used:**
- Code structure suggestions and best practices
- Debugging assistance for complex algorithmic issues
- Documentation writing and README formatting
- Type hints and code annotations
- Makefile creation and build configuration

**Parts of the project where AI assisted:**
- Initial project structure and module organization
- Configuration file parsing logic
- Hexadecimal encoding/decoding functions
- Color palette generation
- Build and packaging setup

**Parts created independently:**
- Core maze generation algorithm implementation
- Visual rendering logic
- User interaction handling
- "42" pattern detection and placement
- Path-finding algorithm

## Team and Project Management

### Team Members and Roles

- **[Login1]** - Lead Developer
  - Maze generation algorithm implementation
  - Core data structures
  - File I/O and configuration parsing

### Planning

**Initial Planning:**
- Week 1: Configuration parsing and data structures
- Week 2: Maze generation algorithm
- Week 3: Visual representation and user interactions
- Week 4: Packaging, documentation, and testing

**Actual Evolution:**
- Week 1-2: Algorithm implementation took longer than expected, required multiple iterations
- Week 3: Visual representation and color system
- Week 4: Bug fixes, "42" pattern, packaging, and documentation

### Retrospective

**What Worked Well:**
- Modular code structure made testing and debugging easier
- Early focus on the core algorithm paid off
- Makefile automation saved significant time
- Reusable module design from the start

**What Could Be Improved:**
- Better time estimation for algorithm complexity
- More comprehensive testing earlier in development
- Earlier integration of visual display
- More frequent git commits for better version control

**Tools Used:**
- **Git** - Version control
- **Visual Studio Code** - Primary IDE
- **Python venv** - Virtual environment management
- **flake8 & mypy** - Code quality and type checking
- **pdb** - Debugging
- **build** - Package building

## Advanced Features

[If you implement bonuses, describe them here]

- Multiple maze generation algorithms (DFS, Prim's, Kruskal's)
- Animated maze generation visualization
- Custom color schemes with gradient support
- [etc.]