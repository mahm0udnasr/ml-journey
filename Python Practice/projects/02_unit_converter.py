weight = float(input("Enter you Weight: "))
unit = input("Kilograms or Pounds (K or L): ")

if unit == "K":
    weight *= 2.205
elif unit == "L":
    weight /= 2.205
else:
    print(f"{unit} was not valid")

print(f"New weight is {round(weight, 1)} {"Lbs." if unit == "K" else "Kgs."}")

