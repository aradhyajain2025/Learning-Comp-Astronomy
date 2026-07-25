observed = ["M31", "M51", "Vega", "Sirius"] #this is a list of observed objects
star_data = ("Sirius", 9.43, -1.46) #this is a tuple containing star data (name, dist in ly, visual mag)
catalog = {                                          # dictionary of star data
    "Vega": {"dist_ly": 25.04, "type": "A0V"}, # A0V is the spectral type of Vega
    "Sirius A": {"dist_ly": 8.6, "type": "A1V"},
    "Betelgeuse": {"dist_ly": 642, "type": "M1-2"} 
}
unique_targets = set(observed) #this is a set of unique observed objects
last_night_observations = {"M31": "Andromeda Galaxy", "M51": "Whirlpool Galaxy", "Vega": "Bright Star", "Sirius": "Brightest Star"} #this is a dictionary of last night's observations
seen_both = unique_targets & last_night_observations.keys() #this is a set of objects that were both observed and seen last night
print(f"Observed both nights: {seen_both}")
for name, props in catalog.items():
    print(f"{name}: Distance = {props['dist_ly']} ly, Type = {props['type']}")
