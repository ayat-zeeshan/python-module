time = int(input("What is the time needed to finish the homework (in minutes)"))
free = input("Will you get any free time after your homework (yes or no)")
if time >= 60:
    start = "Start the homework now"
elif time > 60:
     start = "This is a short session for homework, you can finish it now"
if free == "yes":
    hobby = "Remember to think of a hobby to do after you finish your homework"
else:
    hobby = "No free time after homework"

print ("------------------Daily Plan---------------")
print(f"When to do the homework:  {start}")
print(f"Free time: {hobby}")
