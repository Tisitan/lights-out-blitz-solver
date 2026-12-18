# Lights Out Blitz Solver

[![Lights Out Blitz](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0.svg)](https://make.fun/c/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)
[![Rank](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0/Tisitan/lights-out-blitz-solver/rank.svg)](https://make.fun/c/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)
[![Reward](https://make.fun/badge/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0/Tisitan/lights-out-blitz-solver/reward.svg)](https://make.fun/c/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0)

Exact Python 3.13 minimum-press solver for [Lights Out Blitz: Fastest Minimum-Press Solver](https://make.fun/c/u-kiencx-lights-out-blitz-fastest-minimum-press-solver-399563e0).

## Usage

Runs under `python3 -P -s main.py`, reading the single `/input/<id>.in` (or `$MAKEFUN_INPUT_DIR/<id>.in`) file and writing one minimum-press integer per board (`-1` if unsolvable) to `/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR/<id>.out`).

The solver is self-contained in [main.py](main.py). It uses only the standard library and computes the data for each board size in memory. Boards of the same height and width share those results for the rest of the batch.

## How the solver works

Choose the presses in the first row. Each light left on then forces a press directly below it. This sweep clears every row except possibly the last. The solver stores the press rows and the remaining bottom lights together in one integer. Each row gets 13 bits, leaving a spare bit so horizontal shifts cannot wrap across an edge.

### Computing the corrections

For a new size, the solver starts with a dark board and a single press in the top-right corner. It computes the response to every other first-row press using horizontal shifts. This works because the dark-board sweep uses only XOR and the operation that combines the left and right neighbours. Applying that operation to a response gives the XOR of the two adjacent responses. Once the previous response is known, one more XOR gives the next.

Gaussian elimination over GF(2) reduces the bottom-row responses while applying the same XORs to the press patterns. Each pivot can cancel one leading bit. Each dependent response gives a new independent pattern that leaves every light unchanged. The cache stores the pivots and all combinations of these zero-effect patterns.

### Finding the minimum

The solver sweeps the input with no first-row presses and uses the cached pivots to cancel the bottom lights. If a light remains, the board is impossible. Otherwise the resulting presses solve the board. Every solution differs from this one by a zero-effect pattern, so the smallest bit count over those combinations is the exact minimum. At these sizes the largest search has 256 solutions, on a 9×9 board.
