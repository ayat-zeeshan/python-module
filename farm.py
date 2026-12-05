harvest = int(input("Hello farmer, how many kg of crop did you harvest? "))
fields = int(input("How many fields did you harvest from? "))
money_per_kg = float(input("How much money do you get per kg of crop? "))
pack = int(input("How many kg of crop do you pack in one bag? "))
bags_packed = int(input("How many bags did you pack this year? "))
bags_sold = int(input("How many bags did you sell this year? "))
bonus = int(input("Enter the bonus you received this year in kg: "))

average_per_field = harvest / fields
profit = harvest * money_per_kg
grain_left = (bags_packed - bags_sold) * pack

after_bonus = harvest + bonus
final_bags = after_bonus // pack

print("Total harvest      :", harvest, "kg")
print("Average per field  :", average_per_field, "kg")
print("Total earnings     :", profit)
print("Bags packed        :", bags_packed)
print("Crop left over     :", grain_left, "kg")
print("After bonus crop   :", after_bonus, "kg")
print("Final bags packed  :", final_bags)
