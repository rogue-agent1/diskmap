# treemap

Visualize disk usage as a text-based bar chart. Zero dependencies.

## Usage

```bash
treemap [directory] [--depth N] [-n top]
treemap ~/projects --depth 2 -n 15
```

## Features

- Visual percentage bars
- File/directory icons
- Configurable depth and top-N
- Size formatting (B/K/M/G)
- Skips .git, node_modules, etc.

## Requirements

- Python 3.6+ (stdlib only)
