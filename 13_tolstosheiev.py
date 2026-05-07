RED = "\033[31m"
RESET = "\033[0m"

numbers = [5, 3, -7, -8, 14, 0, 3, 1, -4, 13, -6, -1, -9, 0, 6, 1, 8, 4, 4, -1, 1, 12, 2]

max_value = max(numbers)
min_value = min(numbers)

max_index = numbers.index(max_value)
min_index = numbers.index(min_value)

print(f"Масив {len(numbers)} елементів:")

for number in numbers:
    if number == max_value or number == min_value:
        print(f"{RED}{number}*{RESET}", end=" ")
    else:
        print(number, end=" ")

print()

p = int(input("\nВведіть ціле число p: "))

start = min(max_index, min_index) + 1
end = max(max_index, min_index)

result = []

for number in numbers[start:end]:
    if abs(number) > p:
        result.append(number)

print(f"\nЕлементи між максимальним та мінімальним, які більше {p} по модулю:")

for number in result:
    print(number, end=" ")

print()
