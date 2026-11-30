try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = num1 / num2
    print("Result is", result)
    num1 = float(num1)
    print("The number entered is", num1)
    num1 = complex(num1)
    print("The number entered is", num1)
    num1 = int(num1)
    print("The number entered is", num1)
except ZeroDivisionError:
    print("Division by zero is error !!")
except ValueError:
    print("Please enter valid whole numbers")
except:
    print("Wrong input")
else:
    print("No exceptions")
finally:
    print("This will execute no matter what")
