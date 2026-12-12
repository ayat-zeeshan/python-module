day = input("What day of the week is it? ")
weather = input("What is the weather outside (sunny/rainy/cloudy)? ")
homework = input("And have you done your homework yet?")
if day == "Monday" or day == "Tuesday" or day == "Wednesday" or day == "Thursday" or day == "Friday":
    place = "You need to go to school today! Hope you do well!"
elif day == "Saturday" or day == "Sunday":
    place = "No school today! Enjoy the weekend!"

if weather == "sunny":
    outfit = "No need for an umbrella, but you should take a bottle of water with you to keep you hydrated"
elif weather == "cloudy":
    outfit = "Take an umbrella just in case it gets wet outside"
elif weather == "rainy":
    outfit = "Take an umbrella; you don't want to get wet!"
    
if homework == "yes":
   task = "No need to worry about any homeworks left! Enjoy the rest of your day!"
elif homework == "no":
    task = "Best to do your homework before you leave!"
print("------------Daily Plan------------")
print(f"School- {place}" )
print(f"Weather tip- {outfit}")
print(f"Homework- {task}")