if __name__ == "__main__":
    original = [float(part) for part in input("Введите числа: ").split()]
    if not original:
        print("Ошибка: список пуст")
        raise SystemExit(1)

    lower = float(input("a: "))
    upper = float(input("b: "))
    if lower > upper:
        print("Ошибка: требуется a <= b")
        raise SystemExit(1)

    count = sum(1 for item in original if lower <= item <= upper)
    max_index = original.index(max(original))
    tail_total = sum(original[max_index + 1:], 0.0)

    ordered = original.copy()
    ordered.sort(key=abs, reverse=True)
    print(f"Количество в [a, b]: {count}")
    print(f"Сумма после первого максимума: {tail_total}")
    print(f"Исходный список: {original}")
    print(f"Итоговый список: {ordered}")
