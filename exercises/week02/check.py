import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from checker import need, run


def raises(function, exception, *args):
    try:
        function(*args)
    except exception:
        return True
    except Exception as error:
        raise AssertionError(f"expected {exception.__name__} but got {type(error).__name__}: {error}")
    raise AssertionError(f"expected {exception.__name__} but nothing was raised")


def check_exception(m):
    cls = need(m, "InvalidTemperature")
    assert isinstance(cls, type) and issubclass(cls, Exception), "it must be an exception class"
    assert cls is not Exception, "make your own subclass, do not reuse Exception"


def check_stats(m):
    low, high, mean = need(m, "kelvin_stats")([5800, 3500, 10000])
    assert (low, high) == (3500, 10000), f"got min {low}, max {high}"
    assert abs(mean - 19300 / 3) < 1e-9, f"got mean {mean}"


def check_stats_invalid(m):
    function = need(m, "kelvin_stats")
    cls = need(m, "InvalidTemperature")
    for bad in ([5800, -5], ["hot"], [None, 4000], [True, 4000], []):
        raises(function, cls, bad)


def check_safe_float(m):
    function = need(m, "safe_float")
    assert function("3.5") == 3.5
    assert function("abc") is None
    assert function("abc", -1) == -1
    assert function(None) is None


def check_flux_ratio(m):
    function = need(m, "flux_ratio")
    assert abs(function(0) - 1) < 1e-12
    assert abs(function(5) - 0.01) < 1e-12
    assert abs(function(0, 5) - 100) < 1e-9


def check_describe(m):
    function = need(m, "describe")
    got = function("Vega", "A0V", "bright", mag=0.03, dist=25.04)
    assert got == "Vega [A0V, bright] dist=25.04 mag=0.03", f"got {got!r}"
    assert function("Vega") == "Vega", f"got {function('Vega')!r}"


def check_log(m):
    write, read = need(m, "write_log"), need(m, "read_log")
    rows = [{"target": "M31", "exposure_s": 300, "filter": "V"}, {"target": "Vega", "exposure_s": 5, "filter": "V"}]
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "log.csv"
        write(str(path), rows)
        first = path.read_text().splitlines()[0]
        assert first == "target,exposure_s,filter", f"header was {first!r}"
        got = read(str(path))
    assert got == rows, f"got {got}"
    assert isinstance(got[0]["exposure_s"], float), "exposure_s should be a float"


CHECKS = [
    ("InvalidTemperature is your own exception", check_exception),
    ("kelvin_stats returns min, max, mean", check_stats),
    ("kelvin_stats rejects 5 invalid inputs", check_stats_invalid),
    ("safe_float falls back to the default", check_safe_float),
    ("flux_ratio with a default argument", check_flux_ratio),
    ("describe with *tags and **props", check_describe),
    ("write_log and read_log round trip", check_log),
]

if __name__ == "__main__":
    ok = run("Week 2", CHECKS, HERE)
    sys.exit(0 if ok else 1)
