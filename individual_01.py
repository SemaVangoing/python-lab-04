if __name__ == "__main__":
    values = [int(part) for part in input("Введите 10 целых чисел: ").split()]
    if len(values) != 10:
        print("Ошибка: требуется ровно 10 элементов")
        raise SystemExit(1)

    selected = []
    total = 0
    for item in values:
        if 2 < item < 20 and item % 8 == 0:
            selected.append(item)
            total += item

    compact = [item for item in values if 2 < item < 20 and item % 8 == 0]
    print(f"Сумма: {total}")
    print(f"Количество: {len(selected)}")
    print(f"Проверка включением: {compact == selected}")
