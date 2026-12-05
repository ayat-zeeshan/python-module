# Write a Python program that asks for the temperature (in Celsius), whether it is raining (yes/no), the wind speed (in km/h), and how long the user will be outside (in minutes). Choose a base outfit (heavy coat under 10°C, jacket from 10°C to 17°C, light sweater from 18°C to 25°C, or t-shirt above 25°C). Upgrade light sweater to jacket if the user will be outside for more than 30 minutes and it is windy (over 25 km/h), recommend waterproof boots instead of sneakers if it is raining or temperature is under 5°C, suggest an umbrella only if it is raining and wind speed is 35 km/h or less (otherwise suggest a rain hood), and print a complete outfit summary.
temperature = input("What is the temperature outside today (in celcius)? ")
rain = input("And is it raining (yes or no)? ")
time = input("How long will you be out for (in minutes)? ")
wind = ("(in km/hr) What is the wind speed? ")
if temperature == 10:
    print("I recommend that you wear a jacket")
elif temperature >= 18:
    print ("I recommend that you wear a light sweater")
elif temperature > 25:
    print("I recommend that you wear a t-shirt to keep you cool and comfortable in this heat.")
elif time > 30 and wind>25: 
     print("You should take a jacket outside")
elif temperature < 10:
    print ("I recommend you wear a heavy coat to keep you warm in this freezing temperature")   
    
if     


    
