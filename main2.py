count = 0  # Переменная для подсчета количества

while True:
    a = int(input())
    if a == 0:  # Если ввели 0, прерываем цикл
        break

    # Проверяем кратность 4 или 9
    if a % 4 == 0 or a % 9 == 0:
        count += 1

print(count)