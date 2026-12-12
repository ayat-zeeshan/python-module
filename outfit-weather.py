# Write a Python program that asks for the temperature (in Celsius), whether it is raining (yes/no), the wind speed (in km/h), and how long the user will be outside (in minutes). Choose a base outfit (heavy coat under 10°C, jacket from 10°C to 17°C, light sweater from 18°C to 25°C, or t-shirt above 25°C). Upgrade light sweater to jacket if the user will be outside for more than 30 minutes and it is windy (over 25 km/h), recommend waterproof boots instead of sneakers if it is raining or temperature is under 5°C, suggest an umbrella only if it is raining and wind speed is 35 km/h or less (otherwise suggest a rain hood), and print a complete outfit summary.
temperature = int(input("What is the temperature outside today (in Celsius)? "))
rain = input("Is it raining (yes or no)? ")
wind = int(input("What is the wind speed (in km/h)? "))
time = int(input("How long will you be out for (in minutes)? "))

if temperature < 10:
    outfit = "heavy coat"
elif temperature <= 17:
    outfit = "jacket"
elif temperature <= 25:
    outfit = "light sweater"
else:
    outfit = "t-shirt"

if outfit == "light sweater" and time > 30 and wind > 25:
    outfit = "jacket"

if rain == "yes" or temperature < 5:
    footwear = "waterproof boots"
else:
    footwear = "sneakers"

if rain == "yes" and wind <= 35:
    rain_item = "umbrella"
elif rain == "yes" and wind > 35:
    rain_item = "rain hood"
else:
    rain_item = "nothing"


print("Complete Outfit Summary")
print("Top:", outfit)
print("Footwear:", footwear)
print("Rain Protection:", rain_item)