input_string = input("Введіть числа через пробіл: ")

parts = input_string.split()
numbers = []

for x in parts:         
    num = int(x)           
    numbers.append(num)

unique_numbers = set(numbers)

print("Кількість різних чисел:", len(unique_numbers))
