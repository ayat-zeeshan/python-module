print("Swimming Pool entry checker")

age = int(input("How old are you? ")).lower()
adult = input("Is an adult with you? Yes or No: ").lower()

if age < 12:
    older = "Needed"
    if adult == "Yes":
        allow = "Yes"
    else:
        allow = "No"
else:
    allow = "Yes"
    older = "Not needed"

if age < 4:
    group = "Toddler"
elif age < 12:
    group = "Child"
elif age < 18:
    group = "Teen"
else:
    group = "Adult"

print("-------Swimming Pool entry status-------")
print(f"Age group- {group}")
print(f"Adult- {older}")
print(f"Allowed to go in- {allow}")