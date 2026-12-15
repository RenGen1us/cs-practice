import numpy as np


def numpy_summary(rows):
    values = np.array([row["mass"] for row in rows])
    above_average = values[values > values.mean()]
    table = np.array([[row["mass"], row["length"]] for row in rows])
    return [
        "NumPy",
        f"Форма массива масс: {values.shape}",
        f"Среднее: {values.mean():.2f} г, максимум: {values.max()} г",
        f"Масса выше средней у {len(above_average)} птиц",
        f"Форма таблицы: {table.shape}",
        "Первые три строки (масса в г, длина ласта в мм):",
        str(table[:3, :2]),
    ]
