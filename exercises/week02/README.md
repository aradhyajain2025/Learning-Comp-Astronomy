# Week 2: functions, files and exceptions

**Done when:** the Kelvin function works on 3 inputs, one of them invalid, and the invalid one raises your own exception.
**Project step (in Orbit):** functions, files and exceptions.

Create `drills.py` here from a blank file.

## Exercises

1. `InvalidTemperature`: your own exception class. It must be a subclass of `Exception`, not `Exception` itself.
2. `kelvin_stats(values)` returns `(minimum, maximum, mean)` of a list of temperatures in kelvin. It raises `InvalidTemperature` if any value is not a number (a string, `None`, or a `bool`), is below 0, or if the list is empty.
3. `safe_float(text, default=None)` returns `float(text)`, or `default` if that fails. It must also work when `text` is `None`.
4. `flux_ratio(m1, m2=0.0)` returns the flux of a star of magnitude `m1` relative to one of magnitude `m2`: `10 ** (-0.4 * (m1 - m2))`. Compared with magnitude 0, a star of magnitude 5 is 100 times fainter.
5. `describe(name, *tags, **props)` returns a one-line text. `describe("Vega", "A0V", "bright", mag=0.03, dist=25.04)` gives `Vega [A0V, bright] dist=25.04 mag=0.03` (properties sorted by name). With no tags there are no brackets, and `describe("Vega")` gives `Vega`.
6. `write_log(path, rows)` writes a header line `target,exposure_s,filter` and then one line per row, where each row is a dict with those three keys.
7. `read_log(path)` reads that file back into a list of dicts, with `exposure_s` as a float. This should work for a file that `write_log` made.

Run `python check.py` when you are done.
