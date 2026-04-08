import calc
print(calc.logo)
def add(n1, n2):
    return n1 + n2

def sub(n1, n2):
    return n1 - n2

def mul(n1, n2):
    return n1 * n2

def div(n1, n2):
    if n2 != 0:
        return n1 / n2
    else:
        return "Error! Division by zero."

def neg(n1):
    return -n1

def calc(n1, n2, op):
    start = True
    result = 0
    while start:
        if op == "+":
            result = add(n1, n2)
            print(f"The result is {n1} {op} {n2} = {result}")
        elif op == "-":
            result = sub(n1, n2)
            print(f"The result is {n1} {op} {n2} = {result}")
        elif op == "*":
            result = mul(n1, n2)
            print(f"The result is {n1} {op} {n2} = {result}")
        elif op == "/":
            result = div(n1, n2)
            print(f"The result is {n1} {op} {n2} = {result}")
        else:
            result = "You chose an invalid input, sorry :("

        cont = input("Enter 's' to start over, 'c' to continue, or 'stop' to stop calculating: ")
        if cont == "stop":
            start = False
        elif cont == "c":
            n1 = result
            op = input("Choose an operation:\n+\n-\n*\n/\n")
            n2 = int(input("Enter your second number: "))
        else:
            result = 0
            n1 = int(input("Enter your first number: "))
            n2 = int(input("Enter your second number: "))
            op = input("Choose an operation:\n+\n-\n*\n/\n")



n1 = int(input("Enter your first number: "))
n2 = int(input("Enter your second number: "))
op = input("Choose an operation:\n+\n-\n*\n/\n")
calc(n1, n2, op)
