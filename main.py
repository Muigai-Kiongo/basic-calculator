number1 = int(input("Enter first number: "))
number2 = int(input("Enter second number: "))
operator = input("Choose operator: +, -, *, /: ")

if operator == "+":
    print(number1, "+", number2, "=", number1 + number2)
elif operator == "-":
    print(number1, "-", number2, "=", number1 - number2)
elif operator == "*":
    print(number1, "*", number2, "=", number1 * number2)
elif operator == "/":
    print(number1, "/", number2, "=", number1 / number2)

