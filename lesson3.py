import math  #NASA uses math all the time, math is not calculation, its a module. used for everything from calculating trajectories to optimizing fuel usage.

def calculate_escape_velocity(planet_mass_kg, planet_radius_m):
    G = 6.67430e-11  # Gravitational constant
    escape_velocity = math.sqrt(2 * G * planet_mass_kg / planet_radius_m)
    return escape_velocity

# Earth data
earth_mass_kg = 5.972e24
earth_radius_m = 6.371e6   
print("Escape velocity from Earth:", calculate_escape_velocity(earth_mass_kg, earth_radius_m), "m/s")

# Reuse for Mars
mars_mass = 6.42e23
mars_radius= 3389500
print("Escape velocity from Mars:", calculate_escape_velocity(mars_mass, mars_radius), "m/s")


