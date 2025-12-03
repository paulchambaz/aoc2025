# Advent of Code 2025

Python solutions for Advent of Code 2025.

## Setup

### With Nix

```bash
nix develop
```

### With uv

```bash
uv sync --dev
source .venv/bin/activate
```

## Running

```bash
# Run specific day
python src/runner.py 1

# Test specific day
pytest src/day1.py
```

## Current Solutions

These are the stats for my solutions. The IQM (inter-quartile mean) is computed
for 15 executions of the solutions, loading the file is not included. Please
note that these may vary based on your machine. These have been tested on a
Intel i5-8350U.

| Day | Part 1 LOC | Part 1 IQM | Part 2 LOC | Part 2 IQM |
| --- | ---------- | ---------- | ---------- | ---------- |
| 1   | 8loc       | 1.486ms    | 11loc      | 1.498ms    |
| 2   | 18loc      | 0.159ms    | 19loc      | 0.271ms    |
| 3   | 13loc      | 1.660ms    | 13loc      | 3.027ms    |

The files containing the solutions are located in `src/dayN.py`.
