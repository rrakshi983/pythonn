print("hello\n\tword\n the m n:\\")

##############
def greet(name):
    print(f"hello, {name}")
greet("Alice")    



########
def greet(name):
    print("hello",name)
greet("rakshi")

######
# function with two arguments
def add_numbers(num1,num2):
    sum=num1+num2
    print("SUM:",sum)
# function call with two values  
add_numbers(3,5)

def squre(num):
    result=num*num
    return result
Squre=squre(3)
print("squre:",Squre)

##########
import math

# sqrt computes the square root
square_root = math.sqrt(4)

print("Square Root of 4 is",square_root)

# pow() comptes the power
power = pow(2, 3)

print("2 to the power 3 is",power)