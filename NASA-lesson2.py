# Launch decision

fuel = 75
weather_clear=True

if fuel>50 and weather_clear:
    print("LAUNCH APPROVED!")
elif fuel>30:
    print("Low fuel -- proceed with caution")
else:
    print("ABORT LAUNCH -- not enough fuel")


# Countdown loop
print("Launch in..")
count = 10
while count > 0:
    print(count,"...")
    count = count - 1
print("LIFT OFF")
print("Mission is underway, good luck astronauts!")



#scanning planets
planets = ["Mercury", "venus", "Earth", "Mars", "Jupiter"]
for planet in planets:
    print(f"scanning (planet)...")
