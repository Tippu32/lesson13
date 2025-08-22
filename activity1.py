def add(P:float , Q:float):
    return P + Q

def subtract(P:int , Q:int):
    return P - Q

def multiply(P:int , Q:int):
    return P * Q

def divide(P:int , Q:int):
    return P / Q

print("a mean ADD , s mean SUBTRACT , m mean MULTIPLY , d mean DIVIDE")
num1=int(input("Please enter your first number:"))
num2=int(input("Please enter your second number:"))
operator=(input("Please choose one (a/s/m/d)"))

if operator == "a":
    print(num1,"+",num2,"=" , add(num1,num2))

elif operator == "s":
    print(num1,"-", num2,"=" , subtract(num1,num2))

elif operator == "m":
    print(num1,"*", num2, "=", multiply(num1,num2))

elif operator == "d":
    print(num1,"/" , num2, "=" , divide(num1,num2))

else:
    print("Invalid value")