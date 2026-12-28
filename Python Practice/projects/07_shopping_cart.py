foods = []
prices = []
total = 0

while True:
    food = input("Enter a food to buy (q to quit): ")
    if food.lower() == 'q':
        break
    else:
        price = float(input(f"Enter the price of a {food}: $"))
        foods.append(food)
        prices.append(price)
        
print("--Your Orders--")

for idx, food in enumerate(foods):
    print(f"{food} : {prices[idx]}$")
    total += prices[idx]
    
print(f"Your total is: ${total}")
    
