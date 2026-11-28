name = input("Hello farmer, how many kg of crop did you harvest?")
field = input("And how many fields did you harvest from?")
money_per_kg = input("How much money do you get per kg of crop?") 
pack = input("How many kg of crop did you pack per bag?")
bag = input("How many bags of crop did you pack this year?")
sold = input("How many bags of crop did you sell this year?")
well = input("Was your  profit this year better than last year?")
last_year_profit = input("How much profit did you make last year?")
bonus = input("Enter the bonus you received this year in kg:")
profit = sold*money_per_kg
grain_left = bag-sold
print("Kg of crop harvested: " + name)
print("Average kg per field: " + name/field)
print("profit this year: " + profit)
print("Kg of crop left")      


