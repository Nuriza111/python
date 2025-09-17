def task1():
    # Самое длинное слово (разделитель пробел)
    text = input("Введите строку: ")
    words = text.split()
    longest = max(words, key=len)
    print("Самое длинное слово:", longest)

def task2():
    # Самое длинное слово (разделитель ;)
    text = input("Введите строку (слова через ; ): ")
    words = text.split(";")
    longest = max(words, key=len)
    print("Самое длинное слово:", longest)

def task3():
    # Самое короткое слово (разделитель вводит пользователь)
    text = input("Введите строку: ")
    sep = input("Введите разделитель: ")
    words = text.split(sep)
    shortest = min(words, key=len)
    print("Самое короткое слово:", shortest)

def task4():
    # Поиск слова в строке
    text = input("Введите строку: ")
    word = input("Введите слово для поиска: ")
    if word in text.split():
        print("Слово найдено!")
    else:
        print("Слово не найдено.")

def task5():
    # Подсчет количества слов
    text = input("Введите предложение: ")
    words = text.split()
    print("Количество слов:", len(words))


# Главное меню
while True:
    print("\nМеню:")
    print("1 - Найти самое длинное слово (пробел)")
    print("2 - Найти самое длинное слово (точка с запятой)")
    print("3 - Найти самое короткое слово (разделитель вводит пользователь)")
    print("4 - Найти введённое слово в строке")
    print("5 - Посчитать количество слов в предложении")
    print("0 - Выход")

    choice = input("Выберите задание: ")

    if choice == "1":
        task1()
    elif choice == "2":
        task2()
    elif choice == "3":
        task3()
    elif choice == "4":
        task4()
    elif choice == "5":
        task5()
    elif choice == "0":
        print("Выход из программы...")
        break
    else:
        print("Неверный выбор! Попробуйте снова.")
