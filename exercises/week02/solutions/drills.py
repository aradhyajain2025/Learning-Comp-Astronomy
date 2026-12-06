class InvalidTemperature(ValueError):
    """A temperature that is not a number, is negative, or is missing."""


def kelvin_stats(values):
    cleaned = []
    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value < 0:
            raise InvalidTemperature(f"bad temperature: {value!r}")
        cleaned.append(value)
    if not cleaned:
        raise InvalidTemperature("no temperatures given")
    return min(cleaned), max(cleaned), sum(cleaned) / len(cleaned)


def safe_float(text, default=None):
    try:
        return float(text)
    except (TypeError, ValueError):
        return default


def flux_ratio(m1, m2=0.0):
    return 10 ** (-0.4 * (m1 - m2))


def describe(name, *tags, **props):
    text = name
    if tags:
        text += f" [{', '.join(tags)}]"
    for key in sorted(props):
        text += f" {key}={props[key]}"
    return text


def write_log(path, rows):
    with open(path, "w") as file:
        file.write("target,exposure_s,filter\n")
        for row in rows:
            file.write(f"{row['target']},{row['exposure_s']},{row['filter']}\n")


def read_log(path):
    with open(path) as file:
        header = file.readline().strip().split(",")
        rows = []
        for line in file:
            if not line.strip():
                continue
            row = dict(zip(header, line.strip().split(",")))
            row["exposure_s"] = float(row["exposure_s"])
            rows.append(row)
    return rows
