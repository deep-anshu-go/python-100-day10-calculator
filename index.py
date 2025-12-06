def add(n1, n2):
    return n1 + n2 

def subtract(n1, n2):
    return n1 - n2

def divide(n1, n2):
    return n1/n2

def multiply(n1, n2):
    return n1 * n2 

operations = {"+": add, "-": subtract, "*": multiply, "/": divide}

def calculator():

    should_accumulate = True
    num1 = float(input("Enter first number\n:"))

    while(should_accumulate):
        for symbol in operations:
            print(symbol)
        operation_symbol = input("Input Symbol\n:")
        num2 = float(input("Enter second number\n:"))

        answer = operations[operation_symbol](n1 = num1,n2 = num2)

        choice = input(f"Type 'y' to continue calculating with {answer}, or type 'n'")
        
        if(choice == 'y'):
            num1 = answer
        else:
            calculator()
            
calculator()