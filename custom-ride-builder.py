print("WELCOME TO THE CUSTOM RIDE BUILDER!")
vehicle = input("What vehicle would you like- 1. Bike, 2. Car? (Type 1 or 2) ")
if vehicle == "1":
    brand = input("Which brand would you prefer- 1. BMW, 2. Kawasaki, 3. Ducati? (Type 1, 2 or 3) ")
    if brand == "1":
        choice = "BMW"
        speed = "193 mph"
        seats = "1"
        case = "High speed highway rides and track use"
    elif brand == 2:
        choice = "Kawasaki"
        speed = "186 mph"
        seats = "1"
        case = "Agressive street and track riding"
    elif brand == 3:
        choice = "Ducati"
        speed = "190 mph"
        seats = "1"
        case = "Track- day performance and aggressive cornering"
    else:
        print("Invalid input")
elif vehicle == "2":
    brand = input("Which brand do you prefer- 1. BMW, 2. Mercedes-Benz, 3. Audi (Type 1, 2 or 3)")
    if brand == "1":
        choice = "BMW"
        speed = "180 mph (for M4)"
        seats = "5 (standard)"
        case = "Sporty, driver‑focused daily saloon"
    elif brand == "2":
        choice = "Mercedes- Benz"
        speed = "155 mph"
        seats = "5 (standard)"
        case = "Need for a luxury, comfort-orientated car"
    elif brand == "3":
        choice = "Audi"
        speed = "155 mph"
        seats = "5 (standard)"
        case = "A balanced all-rounder car"
    else:
        print("Invalid input")

print ("---------- Vehicle Status----------")
print (f"Vehicle: {vehicle}")
print(f"Brand choice- {choice} ")
print(f"Top speed- {speed}")
print(f"Seats: {seats}")
print(f"Best case: {case}")
print("Thank you for coming, Goodbye!")


    