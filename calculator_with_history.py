HISTORY_FILE = "history.txt"

def show_history():
    with open(HISTORY_FILE, 'r') as file:
        lines = file.readlines()
    if not lines:
        print("No history found")
    else:
        for line in reversed(lines):
            print(line.strip())

def clear_history():
    with open(HISTORY_FILE, 'w'):
        pass
    print('History cleared.')

def save_to_history(equation, result):
    with open(HISTORY_FILE, 'a') as file:
        file.write(equation + "=" + str(result) + "\n")

def calculate(user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print("Invalid input. Please enter in the format: number operator number")
        return None

    num1 = float(parts[0])
    op = parts[1]
    num2 = float(parts[2])

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            print("Error: Division by zero")
            return None
        result = num1 / num2
    else:
        print("Invalid operator. Please use +, -, *, or /")
        return None

    if int(result) == result:
        result = int(result)
    print("Result:", result)
    save_to_history(user_input, result)

def main():
    print('__SIMPLE CALCULATOR(type history, clear or exit)')
    while True:
        user_input = input("enter calculation(+ - * /) or command(history, clear or exit)")
        if user_input == 'exit':
            print('goodbye')
            break
        elif user_input == 'history':
            show_history()
        elif user_input == 'clear':
            clear_history()
        else:
            calculate(user_input)

main()