def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b

operations = {
    '+':add,
    '-':subtract,
    '*':multiply,
    '/':divide,
}
def calculater():

    should_accumulate = True
    num1 = float(input('Enter first number: '))

    while should_accumulate:
        for symbol in operations:
            print(symbol)
        operation = input('Enter operation: ')
        num2 = float(input('Enter second number: '))
        answer = operations[operation](num1, num2)
        print(f"{num1} {operation} {num2} = {answer}")

        choice = input(f" Type 'y' to continue with{answer} type 'n' to quit: ")
        if choice == 'y':
            num1 =answer
        else:
            should_accumulate = False
            print("\n" * 20 )
            calculater()

calculater()