import math
G = 6.67430e-11  # Gravitational constant in m^3 kg^-1 s^-2
M_sun = 1.989e30  # Mass of the Sun in kg
a = 1.496e11  # Semi-major axis of Earth's orbit in meters
# Calculate the orbital period using Kepler's third law
T_seconds = ((4 * math.pi**2 * a**3) / (G * M_sun))**0.5 #4pi^2 * a^3 / GM_sun, then take the square root
T_years = T_seconds / (60 * 60 * 24 * 365.25)  # Convert seconds to years
print(f"Orbital period of Earth: {T_years:.3f} years") #should print approximately 1 year
is_inner_planet = a < 1.496e11  # Check if the planet is an inner planet (inside Earth's orbit)
print(f"Is Earth an inner planet? {is_inner_planet}") 

