# Реализовать скрипт, в котором должна быть предусмотрена функция расчета заработной платы сотрудника.
# В расчете необходимо использовать формулу: (выработка в часах * ставка в час) + премия.
# Для выполнения расчета для конкретных значений необходимо запускать скрипт с параметрами.

import sys

def salary(hours: float, rate: float, bonus: float) -> float:

    return hours * rate + bonus

def main():

    if len(sys.argv) != 4:
        print("Необходимо ввести: 'python СкриптЗП.py <количество отработанных часов> <ставку сотрудника> <бонусы>'")
        sys.exit(1)

    try:
        hours, rate, bonus = map(float, sys.argv[1:])
    except ValueError:
        print("Все вводимые значения должны быть числами")
        sys.exit(1)

    if hours < 0 or rate < 0 or bonus < 0:
        print("Все вводимые значения должны быть положительными")
        sys.exit(1)

    price = salary(hours, rate, bonus)

    print(f"Количество отработанных часов: {hours}")
    print(f"Ставка сотрудника: {rate}")
    print(f"Премия: {bonus}")
    print(f"Итого к выплате: {price:.2f}")

if __name__ == "__main__":
    main()
