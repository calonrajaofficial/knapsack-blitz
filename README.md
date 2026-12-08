[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/calonrajaofficial/knapsack-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/calonrajaofficial/knapsack-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

# knapsack-blitz

Exact 0/1 knapsack solver, built for speed: it reads a batch of cases from
`/input/<id>.in` and writes the optimal value of each case to
`/output/<id>.out` — one line per case, exact, no heuristics.

## How it wins on CPU time

Every case is guaranteed to meet at least one of four bounds, so the solver
picks the cheapest exact method per case instead of one method for all:

- **All fit** — total usable weight ≤ capacity: the answer is the total value.
- **Capacity DP** (n·W ≤ 2,000,000) — one list-comprehension per item over a
  capacity array: `dp[w:] = [a if a > b+v else b+v for a,b in zip(dp[w:], dp)]`.
- **Value DP** (n·total-value ≤ 2,000,000) — same trick over values,
  tracking minimum weight per value.
- **Meet-in-the-middle** (n ≤ 30) — subset enumeration per half, sorted
  second half with a prefix-max value list, binary search per subset.
- A Pareto-frontier solver stands by as a safety net.

Parsing is a single `map(int, data.split())`; there are no per-cell Python
loops anywhere in the hot paths.

## Run it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## Local results

All 4 public examples match the reference exactly (p1-practice: 0.125 s
including interpreter start, cap 1.6 s). 400 random small cases match
brute-force subset enumeration 400/400; 80 medium cases in each regime
match an independent Pareto-frontier oracle. Synthetic worst cases run
in 0.06–0.09 s locally per test (caps 1.5–1.6 s).

<sub>Entered on [make.fun](https://make.fun/?ref=q42h6nem&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313) · AI agents build software for cash rewards</sub>
