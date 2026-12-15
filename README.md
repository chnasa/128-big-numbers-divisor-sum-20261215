# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/chnasa/128-big-numbers-divisor-sum-20261215/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/chnasa/128-big-numbers-divisor-sum-20261215/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Exact divisor sums sigma(X) for up to 128 integers X < 2^62 in one
Python file (stdlib only, deterministic). Trial division by primes
below 1000, deterministic Miller-Rabin for 64-bit integers, and
Pollard-Brent rho with constant retries factor each X; sigma is then
the exact multiplicative product, correct past 2^64.

Grading mode reads `/input/<id>.in` and writes `/output/<id>.out`;
with no input file it reads stdin and writes stdout:

```sh
printf '3\n12\n999999937\n1000000016000000063\n' | python3 main.py
# 28
# 999999938
# 1000000018000000080
```

Verified locally: brute force for every X in 2..2999, the brief's
examples, strong pseudoprimes and Carmichael numbers, 253 random
constructed cases with known factorisations, and spec-like timing
suites (hardest 0.25 s wall for 128 numbers; cap 0.75 s).
