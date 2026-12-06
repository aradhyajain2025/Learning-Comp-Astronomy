import numpy as np


def fake_stars(n, seed=0):
    rng = np.random.default_rng(seed)
    mag = rng.normal(10, 2, n)
    dist = rng.uniform(10, 1000, n)
    temp = rng.normal(5500, 1000, n)
    return np.column_stack([mag, dist, temp])


def column_stats(arr):
    return arr.mean(axis=0), arr.std(axis=0)


def normalise_columns(arr):
    means, stds = column_stats(arr)
    return (arr - means) / stds


def rows_brighter_than(arr, column, limit):
    return arr[arr[:, column] < limit]


def distance_modulus(d_pc):
    return 5 * np.log10(d_pc) - 5


def pairwise_differences(x):
    x = np.asarray(x)
    return x[:, None] - x[None, :]
