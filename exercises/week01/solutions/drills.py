def read_stars(path):
    stars = []
    with open(path) as file:
        for row in file:
            if not row.strip():
                continue
            name, mag = [part.strip() for part in row.split(",")]
            stars.append((name, float(mag)))
    return stars


def brightest(path):
    stars = read_stars(path)
    if not stars:
        raise ValueError("no stars in the file")
    return min(stars, key=lambda star: star[1])


def faintest(path):
    stars = read_stars(path)
    if not stars:
        raise ValueError("no stars in the file")
    return max(stars, key=lambda star: star[1])


def count_brighter_than(path, limit):
    return sum(1 for _, mag in read_stars(path) if mag < limit)


def report(path):
    name, mag = brightest(path)
    return f"Brightest: {name} ({mag})"
