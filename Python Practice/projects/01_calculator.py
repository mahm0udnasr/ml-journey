op = input("Enter Operation (+, -, /, *, %): ")
num1 = int(input("Enter Number One: "))
num2 = int(input("Enter Number One: "))

if op == "+":
    result = num1 + num2
    print(round(result, 3))
elif op == '-':
    result = num1 - num2
    print(round(result, 3))
elif op == '*':
    result = num1 * num2
    print(round(result, 3))
elif op == '/':
    result = num1 / num2
    print(round(result, 3))
elif op == '%':
    result = num1 % num2
    print(round(result, 3))
else:
    print("Wrong Operation")
