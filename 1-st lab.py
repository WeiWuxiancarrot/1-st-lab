def print_menu():
    """Вывод меню с доступными опциями конвертации"""
    print("\n" + "=" * 50)
    print("          КОНВЕРТЕР ЕДИНИЦ ИЗМЕРЕНИЯ")
    print("=" * 50)
    print("1. Метры ↔ Километры")
    print("2. Градусы Цельсия ↔ Фаренгейты")
    print("3. Килограммы ↔ Фунты")
    print("4. Метры в секунду ↔ Километры в час")
    print("5. Сантиметры ↔ Дециметры")
    print("6. Литр ↔ Галлон (US)")
    print("7. Выход")
    print("=" * 50)
3

def meters_km_converter():
    """Конвертер метров и километров"""
    print("\n--- Конвертер метров и километров ---")
    print("1. Метры → Километры")
    print("2. Километры → Метры")

    choice = input("Выберите направление конвертации (1 или 2): ")

    try:
        value = float(input("Введите значение для конвертации: "))

        if choice == "1":
            result = value / 1000
            print(f"{value} метров = {result} километров")
        elif choice == "2":
            result = value * 1000
            print(f"{value} километров = {result} метров")
        else:
            print("Неверный выбор!")
    except ValueError:
        print("Ошибка! Введите числовое значение.")


def celsius_fahrenheit_converter():
    """Конвертер температур"""
    print("\n--- Конвертер температур ---")
    print("1. Цельсий → Фаренгейт")
    print("2. Фаренгейт → Цельсий")

    choice = input("Выберите направление конвертации (1 или 2): ")

    try:
        value = float(input("Введите температуру: "))

        if choice == "1":
            result = (value * 9 / 5) + 32
            print(f"{value}°C = {result}°F")
        elif choice == "2":
            result = (value - 32) * 5 / 9
            print(f"{value}°F = {result}°C")
        else:
            print("Неверный выбор!")
    except ValueError:
        print("Ошибка! Введите числовое значение.")


def kg_pounds_converter():
    """Конвертер массы"""
    print("\n--- Конвертер массы ---")
    print("1. Килограммы → Фунты")
    print("2. Фунты → Килограммы")

    choice = input("Выберите направление конвертации (1 или 2): ")

    try:
        value = float(input("Введите значение массы: "))

        if choice == "1":
            result = value * 2.20462
            print(f"{value} кг = {result} фунтов")
        elif choice == "2":
            result = value / 2.20462
            print(f"{value} фунтов = {result} кг")
        else:
            print("Неверный выбор!")
    except ValueError:
        print("Ошибка! Введите числовое значение.")


def speed_converter():
    """Конвертер скорости"""
    print("\n--- Конвертер скорости ---")
    print("1. м/с → км/ч")
    print("2. км/ч → м/с")

    choice = input("Выберите направление конвертации (1 или 2): ")

    try:
        value = float(input("Введите значение скорости: "))

        if choice == "1":
            result = value * 3.6
            print(f"{value} м/с = {result} км/ч")
        elif choice == "2":
            result = value / 3.6
            print(f"{value} км/ч = {result} м/с")
        else:
            print("Неверный выбор!")
    except ValueError:
        print("Ошибка! Введите числовое значение.")


def cm_dm_converter():
    """Конвертер сантиметров и дециметров"""
    print("\n--- Конвертер сантиметров и дециметров ---")
    print("1. Сантиметры → Дециметры")
    print("2. Дециметры → Сантиметры")

    choice = input("Выберите направление конвертации (1 или 2): ")

    try:
        value = float(input("Введите значение длины: "))

        if choice == "1":
            result = value / 10
            print(f"{value} см = {result} дм")
        elif choice == "2":
            result = value * 10
            print(f"{value} дм = {result} см")
        else:
            print("Неверный выбор!")
    except ValueError:
        print("Ошибка! Введите числовое значение.")


def liter_gallon_converter():
    """Конвертер объема"""
    print("\n--- Конвертер объема ---")
    print("1. Литр → Галлон (US)")
    print("2. Галлон (US) → Литр")

    choice = input("Выберите направление конвертации (1 или 2): ")

    try:
        value = float(input("Введите значение объема: "))

        if choice == "1":
            result = value / 3.78541
            print(f"{value} литров = {result} галлонов (US)")
        elif choice == "2":
            result = value * 3.78541
            print(f"{value} галлонов (US) = {result} литров")
        else:
            print("Неверный выбор!")
    except ValueError:
        print("Ошибка! Введите числовое значение.")


def main():
    """Основная функция программы"""
    print("Добро пожаловать в универсальный конвертер!")
    print("Эта программа позволяет конвертировать различные единицы измерения.")

    while True:
        print_menu()

        choice = input("Выберите тип конвертации (1-7): ")

        if choice == "1":
            meters_km_converter()
        elif choice == "2":
            celsius_fahrenheit_converter()
        elif choice == "3":
            kg_pounds_converter()
        elif choice == "4":
            speed_converter()
        elif choice == "5":
            cm_dm_converter()
        elif choice == "6":
            liter_gallon_converter()
        elif choice == "7":
            print("Спасибо за использование конвертера! До свидания!")
            break
        else:
            print("Неверный выбор! Пожалуйста, выберите от 1 до 7.")

        # Пауза перед следующим выбором
        input("\nНажмите Enter для продолжения...")


# Запуск программы
if __name__ == "__main__":
    main()
