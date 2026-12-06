# Week 3: NumPy arrays and broadcasting

**Done when:** mean and std of a 100 by 3 fake star array are computed with no loop and match a hand check on 5 rows.
**Project step (in Orbit):** NumPy arrays and broadcasting.

Create `drills.py` here from a blank file, and start it with `import numpy as np`. **No `for` loops anywhere in this file.**

Star arrays have one row per star and three columns: magnitude, distance in parsecs, temperature in kelvin.

## Exercises

1. `fake_stars(n, seed=0)` returns an `n` by 3 array. Use `np.random.default_rng(seed)`: magnitudes from a normal distribution (mean 10, std 2), distances uniform between 10 and 1000, temperatures normal (mean 5500, std 1000). The same seed must give the same array.
2. `column_stats(arr)` returns `(means, stds)`, one value per column. Use the population standard deviation (NumPy's default).
3. `normalise_columns(arr)` returns the array with each column shifted to mean 0 and scaled to std 1. This is broadcasting: one line, no loop.
4. `rows_brighter_than(arr, column, limit)` returns only the rows whose value in `column` is below `limit` (a boolean mask).
5. `distance_modulus(d_pc)` returns `5 * log10(d) - 5`. It must work for one number or a whole array.
6. `pairwise_differences(x)` returns an `n` by `n` array where entry `[i, j]` is `x[i] - x[j]`. Use `x[:, None]`.

## Hand check

Take this array: columns 1 to 5, 10 to 50, 100 to 500 (rows `[1, 10, 100]`, `[2, 20, 200]`, ...). The column means are 3, 30, 300 and the stds are the square root of 2 times 1, 10 and 100. Do it on paper first, then compare.

Run `python check.py` when you are done.
