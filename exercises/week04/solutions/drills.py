import re

import numpy as np


def haversine(ra1, dec1, ra2, dec2):
    ra1, dec1, ra2, dec2 = (np.radians(np.asarray(v, dtype=float)) for v in (ra1, dec1, ra2, dec2))
    a = np.sin((dec2 - dec1) / 2) ** 2 + np.cos(dec1) * np.cos(dec2) * np.sin((ra2 - ra1) / 2) ** 2
    return np.degrees(2 * np.arcsin(np.sqrt(np.clip(a, 0, 1))))


def hms_to_deg(text):
    hours, minutes, seconds = re.fullmatch(r"\s*(\d+)h(\d+)m([\d.]+)s\s*", text).groups()
    return 15 * (int(hours) + int(minutes) / 60 + float(seconds) / 3600)


def dms_to_deg(text):
    sign, degrees, minutes, seconds = re.fullmatch(r"\s*([+-]?)(\d+)d(\d+)m([\d.]+)s\s*", text).groups()
    value = int(degrees) + int(minutes) / 60 + float(seconds) / 3600
    return -value if sign == "-" else value


def separations_from(ref, points):
    ra, dec = np.array(points, dtype=float).T
    return haversine(ref[0], ref[1], ra, dec)


def nearest(ref, named_points):
    return min(named_points, key=lambda name: haversine(*ref, *named_points[name]))
