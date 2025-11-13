def do_math(math_expr):
    math_expr = math_expr.replace(' ', '')
    
    # Проверка на пустое выражение
    if not math_expr:
        print("Ошибка: пустое выражение")
        return None
    
    numbers = []
    operators = []
    
    i = 0
    current_num = ''
    
    while i < len(math_expr):
        char = math_expr[i]
        
        if char.isdigit() or char == '.':
            current_num += char
        else:
            if current_num:
                try:
                    numbers.append(float(current_num))
                except ValueError:
                    print(f"Ошибка: неверный формат числа '{current_num}'")
                    return None
                current_num = ''
            operators.append(char)
        
        i += 1
    
    if current_num:
        try:
            numbers.append(float(current_num))
        except ValueError:
            print(f"Ошибка: неверный формат числа '{current_num}'")
            return None
    
    # Проверка соответствия количества чисел и операторов
    if len(numbers) != len(operators) + 1:
        print("Ошибка: неверный формат выражения")
        return None
    
    # Обработка умножения и деления
    i = 0
    while i < len(operators):
        if operators[i] in ['*', '/']:
            if operators[i] == '*':
                result = numbers[i] * numbers[i+1]
            else:
                if numbers[i+1] == 0:
                    print("Ошибка: деление на ноль")
                    return None
                result = numbers[i] / numbers[i+1]
            
            numbers[i] = result
            numbers.pop(i+1)
            operators.pop(i)
        else:
            i += 1
    
    # Обработка сложения и вычитания
    result = numbers[0]
    for i in range(len(operators)):
        if operators[i] == '+':
            result += numbers[i+1]
        elif operators[i] == '-':
            result -= numbers[i+1]
    
    print(f"Результат: {result}")
    return result

def show_help():
    print("\n=== КАЛЬКУЛЯТОР ===")
    print("exit - Выход")
    print("help - Помощь")
    print("clear - Очистить экран")
    print("Доступные операции: + - * /")
    print("Пример: 2+3*4")
    print("===================\n")

print("Добро пожаловать в калькулятор!")
show_help()

command = ''
while command != 'exit':
    command = str(input('Введите выражение > '))
    
    if command == 'help':
        show_help()
    elif command == 'clear':
        print("\n" * 50)  # Очистка экрана
    elif command == 'exit':
        print("До свидания!")
    elif command.strip() == '':
        continue
    else:
        do_math(command)