# Week 4: angular separation

**Done when:** your haversine function is within 0.001 degrees of an online calculator for 3 pairs.
**Project step (in Orbit):** angular separation (haversine) with NumPy.

Create `drills.py` here from a blank file, starting with `import numpy as np` and `import re`.

The haversine formula for two points on a sphere (longitude `ra`, latitude `dec`, all converted to radians):

```
a = sin^2((dec2 - dec1) / 2) + cos(dec1) * cos(dec2) * sin^2((ra2 - ra1) / 2)
separation = 2 * arcsin(sqrt(a))
```

## Exercises

1. `haversine(ra1, dec1, ra2, dec2)` takes degrees and returns the separation in degrees. It must work for single numbers and for NumPy arrays. Clip `a` to the range 0 to 1 before the square root, so rounding errors cannot crash `arcsin`.
2. `hms_to_deg("22h03m10.8s")` converts a right ascension to degrees (one hour is 15 degrees). Use `re` to pull out the three numbers.
3. `dms_to_deg("+18d53m04s")` converts a declination to degrees. The sign belongs to the whole value: `"-00d30m00s"` is -0.5, not +0.5. Watch this one.
4. `separations_from(ref, points)` takes a reference `(ra, dec)` and a list of `(ra, dec)` pairs, and returns an array of separations.
5. `nearest(ref, named_points)` takes a reference `(ra, dec)` and a dict of `name: (ra, dec)` and returns the name of the closest one.

## Compare with an online calculator

The checks compare you with a second formula (the spherical law of cosines). The plan's done-when also asks you to compare 3 pairs with an online angular separation calculator, so do that by hand once and note the values in `LOOKUPS.md`.

Run `python check.py` when you are done.
