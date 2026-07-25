name = "Some Star" #some star name
mass_earth = 0.692 #mass of the star in terms of Earth's mass (float)
radius_earth = 0.85 #radius of the star in terms of Earth's radius (float)
discovery_year = 1995 #year the star was discovered (int)
is_habitable = False #whether the star is habitable or not (boolean)
flux = complex(1.5 , 0.5) #flux of the star (complex number)
print(type(mass_earth))         
print(f"{name} discovered in {discovery_year}")
print(f"Mass: {mass_earth} M_earth")
print(f"Radius: {radius_earth} R_earth")
print(f"Is Habitable: {is_habitable}")
print(f"Flux: {flux}")

def classify_star(temperature_K):
    """Morgan-Keenan Spectral Classification [rough]"""
    if temperature_K >= 30000:
        return "O"
    elif temperature_K >= 10000:
        return "B"
    elif temperature_K >= 7500:
        return "A"
    elif temperature_K >= 6000:
        return "F"
    elif temperature_K >= 5200:
        return "G"
    elif temperature_K >= 3700:
        return "K"
    else:
        return "M"
T_eq = 288 #Earth's suitable temperature
zone = "habitable" if 200 <= T_eq <= 350 else "Extreme conditions, inhabitable"
print(f"Earth: {classify_star(5778)}-type, {zone} zone")

