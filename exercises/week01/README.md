# Week 1: reading a star list

**Done when:** your script prints Sirius A -1.46 from the CSV even with blank rows, and it is committed with a clear message.
**Project step (in Orbit):** finish the brightest-star script. These drills are the 30-minute warm-up before it.

Create `drills.py` here from a blank file. Use `with open(...)` for every file. No `file.close()` needed then.

The CSV looks like this, and may have spaces around the commas and blank rows anywhere:

```
Vega , 0.03
Sirius A , -1.46

Betelgeuse , 0.45
```

## Exercises

1. `read_stars(path)` returns a list of `(name, magnitude)` tuples. Names are stripped of spaces, magnitudes are floats, blank rows are skipped.
2. `brightest(path)` returns the `(name, magnitude)` of the brightest star. Lower magnitude means brighter. On a file with no stars it raises `ValueError`.
3. `faintest(path)` returns the `(name, magnitude)` of the faintest star.
4. `count_brighter_than(path, limit)` returns how many stars have a magnitude below `limit`.
5. `report(path)` returns the text `Brightest: Sirius A (-1.46)` for the example above, built with an f-string.

## Git drill (no check, do it in the terminal)

From memory, with no notes: check what changed, stage this folder, commit it with a message, and look at the last three commits in one line each. Then write the four commands in your own words in `../LOOKUPS.md` if you had to look any of them up.

Run `python check.py` when you are done.
