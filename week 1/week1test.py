file = open("brightnessweek1.csv" , "r")
brightest_name = None
brightest_mag = None
for row in file:
    stars = [f.strip() for f in row.split(",")]
    name = stars[0]
    mag = float(stars[1])
    if brightest_mag is None or mag < brightest_mag:
        brightest_mag = mag
        brightest_name = name
print(brightest_name, brightest_mag)