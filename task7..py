import csv
import math


def central_difference(f, x0: float, h: float) -> float:
    """Вычисляет приближенную первую производную методом центральной разности."""
    return (f(x0 + h) - f(x0 - h)) / (2 * h)


def main():
    f = math.sin
    x0 = math.pi / 4
    h = 0.1

    approx_derivative = central_difference(f, x0, h)
    exact_derivative = math.cos(x0)
    abs_error = abs(exact_derivative - approx_derivative)

    print("=== Результаты численного дифференцирования ===")
    print("Функция: f(x) = sin(x)")
    print(f"Точка x0 = pi/4 ≈ {x0:.10f}")
    print(f"Шаг h = {h}")
    print(f"Приближенное значение f'(x0): {approx_derivative:.10f}")
    print(f"Точное значение cos(pi/4):    {exact_derivative:.10f}")
    print(f"Абсолютная погрешность:       {abs_error:.10e}")

    output_file = "central_difference_results.csv"
    headers = [
        "function",
        "x0",
        "h",
        "approximate_derivative",
        "exact_derivative",
        "absolute_error",
    ]
    row = [
        "sin(x)",
        x0,
        h,
        approx_derivative,
        exact_derivative,
        abs_error,
    ]

    with open(output_file, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(headers)
        writer.writerow(row)

    print(f"\nДанные успешно экспортированы в файл: {output_file}")


if __name__ == "__main__":
    main()
