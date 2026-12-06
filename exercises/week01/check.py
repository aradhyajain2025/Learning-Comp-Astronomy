import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from checker import need, run

CSV = "Vega , 0.03\nSirius A , -1.46\n\nBetelgeuse , 0.45\nAltair , 0.76\n\n"


def on_csv(text, action):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "stars.csv"
        path.write_text(text)
        return action(str(path))


def check_read(m):
    got = [tuple(s) for s in on_csv(CSV, need(m, "read_stars"))]
    assert got == [("Vega", 0.03), ("Sirius A", -1.46), ("Betelgeuse", 0.45), ("Altair", 0.76)], f"got {got}"


def check_brightest(m):
    got = tuple(on_csv(CSV, need(m, "brightest")))
    assert got == ("Sirius A", -1.46), f"got {got}"


def check_brightest_empty(m):
    function = need(m, "brightest")
    try:
        on_csv("\n\n", function)
    except ValueError:
        return
    raise AssertionError("brightest should raise ValueError when there are no stars")


def check_faintest(m):
    got = tuple(on_csv(CSV, need(m, "faintest")))
    assert got == ("Altair", 0.76), f"got {got}"


def check_count(m):
    function = need(m, "count_brighter_than")
    assert on_csv(CSV, lambda p: function(p, 0.5)) == 3
    assert on_csv(CSV, lambda p: function(p, -5)) == 0


def check_report(m):
    got = on_csv(CSV, need(m, "report"))
    assert got == "Brightest: Sirius A (-1.46)", f"got {got!r}"


CHECKS = [
    ("read_stars skips blank rows and strips spaces", check_read),
    ("brightest finds Sirius A", check_brightest),
    ("brightest raises ValueError with no stars", check_brightest_empty),
    ("faintest finds Altair", check_faintest),
    ("count_brighter_than counts below the limit", check_count),
    ("report builds the sentence with an f-string", check_report),
]

if __name__ == "__main__":
    ok = run("Week 1", CHECKS, HERE)
    sys.exit(0 if ok else 1)
