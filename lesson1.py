## Mission Control
print(" Welcome to NASA Mission Control!")

# Variables store
mission_name = "Artemis III"
distance_to_moon_km = 384400    # integer
current_speed_kms = 10.5    # float(has decimal)
fuel_percent = 85.0 
crew_size = 4
launch_success = True     #boolean

print("Mission:", mission_name)   # pulling variable from above called Artemis
print("Distance to Moon:", distance_to_moon_km, "km")
print("Current speed:", current_speed_kms, "km/s")


# Calculate travel time
time_to_moon_seconds = distance_to_moon_km / current_speed_kms
print(f"Time to reach Moon at current speed: {time_to_moon_seconds:.2f} seconds") # the print with f stands for format, basically stuffing a variable into text

# Simple fuel calculation
fuel_needed = distance_to_moon_km * 0.001
print("Fuel needed (simplified):", fuel_needed, "units")

