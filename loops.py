start = int(input("What number do you want to start the sequence with? "))
stop = int(input("What number do you want to stop the sequence at? "))
question = input("Do you want to skip a value of numbers in between (Type yes or no)")
if question == "yes":
    step = int(input("What is the value of numbers you want to skip in between your sequence(provide 1 number which fits between your start and stop value)"))
else:
    step = 1


for i in range(start, stop+1, step):
    print(i)
