from statistics import mean


if __name__ == "__main__":
    measurements = tuple(float(part) for part in input("Измерения: ").split())
    if not measurements:
        print("Ошибка: кортеж измерений пуст")
        raise SystemExit(1)

    summary = (min(measurements), max(measurements), mean(measurements))
    lowest, highest, average = summary
    print(f"Исходный кортеж: {measurements}")
    print(f"Минимум: {lowest}")
    print(f"Максимум: {highest}")
    print(f"Среднее: {average}")
