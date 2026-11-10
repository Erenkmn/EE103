from recap import is_even_or_odd

oddoreven = is_even_or_odd
print(oddoreven(10))
print(is_even_or_odd(10))

def calculator(operation , x,y):
    if operation == "multiply":
        return x * y
    elif operation == "add":
        return x + y
    elif operation == "subtract":
        return x - y
    elif operation == "divide":
        if y != 0:
            return x / y
        else:
            return "Error: Division by zero"
    else:
        return "Error: Invalid operation"

class Calculator:
    def calculator(self, operation, x, y):
        return operation(x, y)

calc = Calculator()
x, y = 3, 5


print(calc.calculator(lambda a, b: a + b, x, y))  
print(calc.calculator(lambda a, b: a - b, x, y))  
print(calc.calculator(lambda a, b: a * b, x, y)) 
print(calc.calculator(lambda a, b: a / b, x, y)) 


def count_even(interval):
    count = 0
    for i in range(interval):
        if oddoreven(i) == "Even":
                count += 1
    return count

evven = int(input("Enter an integer: "))
print((lambda x: x%2 == 0)(evven))
print((lambda y: y**2)(evven))
