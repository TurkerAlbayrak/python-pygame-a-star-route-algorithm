# A* Pathfinding Visualizer

An interactive shortest path visualizer built with Python and Pygame, using the A* (A-Star) algorithm.

## Features

- Interactive grid (40x40 cells on an 800x800 canvas)
- Set start and end points with mouse clicks
- Randomly generate obstacles with a keypress
- Visualize the computed shortest path in real time
- Clear and reset the grid instantly

## Requirements

- Python 3.x
- Pygame

```bash
pip install pygame
```

## Usage

```bash
python main.py
```

| Input | Action |
|---|---|
| Left click | Set start point |
| Right click | Set end point |
| Space | Generate random obstacles |
| Enter | Run A* and display path |
| C | Clear the grid |

## How It Works

The A* algorithm uses the Manhattan distance heuristic to efficiently find the shortest path between two points on the grid. Obstacles block traversal; the algorithm explores neighbors in four directions (up, down, left, right) and reconstructs the optimal path once the end node is reached.
