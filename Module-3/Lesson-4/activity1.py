#using a try and except 
try:
    number = int(input("Enter a number: "))
    print("The number entered is", number)
    number = float(number)
    print("The number entered is", number)
    number = complex(number)
    print("The number entered is", number)
    number = int(number)
    print("The number entered is", number)
#using value error 
except ValueError as ex:
    print("Exception:", ex)

