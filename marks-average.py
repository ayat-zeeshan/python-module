name = input("Hello user, what is your name? ")
school = input("... and what school do you go to? ")
english = int(input("what was your english test marks out of 100? "))
maths = int(input("what was your maths test marks out of 100? "))
biology = int(input("what was your biology test marks out of 100? "))
physics = int(input("what was your physics test marks out of 100? "))
chemistry = int(input("what was your chemistry test marks out of 100? "))
total = english + maths + biology + physics + chemistry
average = total / 5
average_per = total / 5
print(f"So, {name} your total marks for all 5 of these subjects are {total} , your average is {average} meaning that your average percentage is {average_per}%")