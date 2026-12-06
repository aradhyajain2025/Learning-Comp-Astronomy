import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from checker import need, run

try:
    import numpy as np
except ImportError:
    sys.exit("numpy is missing. Run `conda activate astro` first.")


def law_of_cosines(ra1, dec1, ra2, dec2):
    """An independent formula to compare against."""
    ra1, dec1, ra2, dec2 = map(math.radians, (ra1, dec1, ra2, dec2))
    c = math.sin(dec1) * math.sin(dec2) + math.cos(dec1) * math.cos(dec2) * math.cos(ra1 - ra2)
    return math.degrees(math.acos(max(-1.0, min(1.0, c))))


SIRIUS, BETELGEUSE, VEGA = (101.2872, -16.7161), (88.7929, 7.4071), (279.2347, 38.7837)


def check_known(m):
    f = need(m, "haversine")
    for args, want in [((0, 0, 90, 0), 90), ((0, 0, 180, 0), 180), ((0, 90, 0, -90), 180),
                       ((10, 20, 10, 20), 0), ((0, 0, 1, 0), 1), ((359.5, 0, 0.5, 0), 1)]:
        got = f(*args)
        assert abs(got - want) < 1e-6, f"{args} gave {got}, expected {want}"


def check_stars(m):
    f = need(m, "haversine")
    for a, b in [(SIRIUS, BETELGEUSE), (SIRIUS, VEGA), (BETELGEUSE, VEGA)]:
        got, want = f(*a, *b), law_of_cosines(*a, *b)
        assert abs(got - want) < 1e-6, f"{a} to {b}: got {got}, expected {want}"


def check_arrays(m):
    got = need(m, "haversine")(np.array([0, 0]), np.array([0, 0]), np.array([90, 180]), np.array([0, 0]))
    assert np.allclose(got, [90, 180]), f"got {got}"


def check_hms(m):
    f = need(m, "hms_to_deg")
    assert abs(f("22h03m10.8s") - 330.795) < 1e-9, f"got {f('22h03m10.8s')}"
    assert abs(f("00h00m00s")) < 1e-12


def check_dms(m):
    f = need(m, "dms_to_deg")
    assert abs(f("+18d53m04s") - (18 + 53 / 60 + 4 / 3600)) < 1e-9
    assert abs(f("-16d42m58s") - (-(16 + 42 / 60 + 58 / 3600))) < 1e-9
    assert abs(f("-00d30m00s") + 0.5) < 1e-9, f"-00d30m00s gave {f('-00d30m00s')}, expected -0.5"


def check_separations(m):
    got = np.asarray(need(m, "separations_from")((0, 0), [(90, 0), (0, 45), (180, 0)]))
    assert np.allclose(got, [90, 45, 180]), f"got {got}"


def check_nearest(m):
    got = need(m, "nearest")((0, 0), {"A": (10, 0), "B": (1, 1), "C": (180, 0)})
    assert got == "B", f"got {got!r}"


CHECKS = [
    ("haversine on known cases, including the 0/360 wrap", check_known),
    ("haversine matches the law of cosines for 3 star pairs", check_stars),
    ("haversine works on arrays", check_arrays),
    ("hms_to_deg parses right ascension", check_hms),
    ("dms_to_deg keeps the sign (-00d30m00s)", check_dms),
    ("separations_from a reference", check_separations),
    ("nearest returns a name", check_nearest),
]

if __name__ == "__main__":
    ok = run("Week 4", CHECKS, HERE)
    sys.exit(0 if ok else 1)
