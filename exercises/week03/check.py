import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from checker import need, run

try:
    import numpy as np
except ImportError:
    sys.exit("numpy is missing. Run `conda activate astro` first.")

HAND = np.array([[1, 10, 100], [2, 20, 200], [3, 30, 300], [4, 40, 400], [5, 50, 500]], dtype=float)


def check_fake(m):
    function = need(m, "fake_stars")
    a, b, c = function(100, seed=1), function(100, seed=1), function(100, seed=2)
    assert np.shape(a) == (100, 3), f"shape was {np.shape(a)}"
    assert np.array_equal(a, b), "the same seed should give the same array"
    assert not np.array_equal(a, c), "a different seed should give a different array"
    assert 10 <= a[:, 1].min() and a[:, 1].max() <= 1000, "distances should be between 10 and 1000"


def check_stats(m):
    means, stds = need(m, "column_stats")(HAND)
    assert np.allclose(means, [3, 30, 300]), f"means were {means}"
    assert np.allclose(stds, np.sqrt(2) * np.array([1, 10, 100])), f"stds were {stds}"


def check_stats_big(m):
    arr = need(m, "fake_stars")(100, seed=3)
    means, stds = need(m, "column_stats")(arr)
    assert np.allclose(means, arr.mean(axis=0)) and np.allclose(stds, arr.std(axis=0))


def check_normalise(m):
    out = need(m, "normalise_columns")(HAND)
    assert np.allclose(out[0], -np.sqrt(2)), f"first row was {out[0]}"
    assert np.allclose(out.mean(axis=0), 0) and np.allclose(out.std(axis=0), 1)


def check_rows(m):
    out = need(m, "rows_brighter_than")(HAND, 0, 3)
    assert np.array_equal(out, HAND[:2]), f"got {out}"


def check_modulus(m):
    function = need(m, "distance_modulus")
    assert abs(function(10)) < 1e-12 and abs(function(100) - 5) < 1e-12
    assert np.allclose(function(np.array([10, 100, 1000])), [0, 5, 10])


def check_pairwise(m):
    out = need(m, "pairwise_differences")([1, 2, 4])
    assert np.array_equal(out, [[0, -1, -3], [1, 0, -2], [3, 2, 0]]), f"got {out}"


def check_no_loops(m):
    tree = ast.parse(Path(m.__file__).read_text())
    loops = [n for n in ast.walk(tree) if isinstance(n, (ast.For, ast.While, ast.comprehension))]
    assert not loops, f"drills.py has a loop on line {loops[0].lineno if hasattr(loops[0], 'lineno') else '?'}; use NumPy operations instead"


CHECKS = [
    ("fake_stars is the right shape and repeatable", check_fake),
    ("column_stats matches the hand check", check_stats),
    ("column_stats matches NumPy on 100 stars", check_stats_big),
    ("normalise_columns by broadcasting", check_normalise),
    ("rows_brighter_than with a boolean mask", check_rows),
    ("distance_modulus for one number and arrays", check_modulus),
    ("pairwise_differences with x[:, None]", check_pairwise),
    ("no for loops in drills.py", check_no_loops),
]

if __name__ == "__main__":
    ok = run("Week 3", CHECKS, HERE)
    sys.exit(0 if ok else 1)
