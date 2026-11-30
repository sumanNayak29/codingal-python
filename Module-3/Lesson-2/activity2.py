#define function to calculate cube
def cube(number):
  return number*number*number

# define function to calculate square
def square(number):
  return number*number
  
#define a function which will execute cube function if the user entered number is divisible by 3
def by_three(number):
  if number %3 ==0:
    print("number is divisible by 3")
    return cube(number)
  elif number %2 ==0:
    print("number is divisible by 2")
    return square(number)
  else:
    return False

#display result
print(by_three(9))
print(by_three(4))
print(by_three(6))
print(by_three(7))
