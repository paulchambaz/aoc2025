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
| 4   | 5loc       | 1.821ms    | 16loc      | 4.940ms    |
| 5   | 24loc      | 0.610ms    | 20loc      | 0.191ms    |
| 6   | 9loc       | 1.193ms    | 12loc      | 1.832ms    |
| 7   | 12loc      | 0.923ms    | 10loc      | 1.028ms    |
| 8   | 12loc      | 5.809ms    | 6loc       | 5.901ms    |
| 9   | 8loc       | 3.527ms    | 38loc      | 18.010ms   |
| 10  | 30loc      | 58.742ms   | 29loc      | 96.213ms   |
| 11  | 34loc      | 1.375ms    | 38loc      | 1.640ms    |
| 12  | 16loc      | 2.957ms    |            |            |

The files containing the solutions are located in `src/dayN.py`.
