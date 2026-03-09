#importing square root from math
from math import sqrt, radians, sin, cos, tan, log, exp, pi

user_name = input("What's your name? ")
print("Welcome,", user_name + "!")
print("Type 'done' or 'exit' when you are done calculating to stop the calculator.")

ans = 0
while True:
    calc = input("Type your calculation: ")
    if calc.lower() == "done" or calc.lower() == "exit":
        print("Goodbye", user_name + "!")
        break
    try:
        result = eval(calc, {"ans": ans})
        print(result)
        ans = result
    except:
        print("Incorrect input. Please try again.")
