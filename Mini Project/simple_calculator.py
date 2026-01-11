#shri_ganeshaye_namah

#calculator project

print("Welcome to Krishna's simple calculator!")


def add(x , y):
    return x+y

def substract(x , y):
    return x - y

def multiply(x , y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Divison by Zero"
    return x / y

print("select your operation:")
print ("1. Add")
print ("2. Substract")
print ("3. Multiply")
print ("4. Divide")

choise = input("Enter your choise (1/2/3/4):")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter Second number: "))

if choise == '1':
    print("Result: ", add(num1 , num2))
elif choise == '2':
    print("Result: ", substract(num1 , num2))
elif choise == '3':
    print("Result: ", multiply(num1 , num2))
elif choise == '4':
    print("Result: ", divide(num1 , num2))
else:
    print("Invalid Input")

