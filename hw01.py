import pulp

def main():
    # Ініціалізація моделі
    model = pulp.LpProblem("Maximize_Total_Production", pulp.LpMaximize)

    # Визначення змінних (кількість одиниць продукції)
    L = pulp.LpVariable("Lemonade", lowBound=0, cat="Integer")
    F = pulp.LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

    # Функція цілі: максимізувати сумарний випуск
    model += L + F, "Total_Production"

    # Додавання обмежень ресурсів
    # Вода: на 1 Лимонад потрібно 2, на 1 Сік потрібно 1. Всього 100
    model += 2 * L + 1 * F <= 100, "Water"

    # Цукор: тільки для Лимонаду 1 од. на 1 продукт. Всього 50
    model += 1 * L <= 50, "Sugar"

    # Лимонний сік: тільки для Лимонаду 1 од. на 1 продукт. Всього 30
    model += 1 * L <= 30, "Lemon_Juice"

    # Фруктове пюре: тільки для Соку 2 од. на 1 продукт. Всього 40
    model += 2 * F <= 40, "Fruit_Puree"

    model.solve()

    print("Status:", pulp.LpStatus[model.status])
    print("Виробляти Лимонаду (L):", int(L.varValue))
    print("Виробляти Фруктового соку (F):", int(F.varValue))
    print("Максимальна загальна кількість:", int(pulp.value(model.objective)))


if __name__ == "__main__":
    main()
