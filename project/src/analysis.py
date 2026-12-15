from statistics import mean

import matplotlib
import numpy as np

from load_data import ROOT, load_data

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def masses_by(rows, key):
    groups = {}
    for row in rows:
        groups.setdefault(row[key], []).append(row["mass"])
    return {name: mean(groups[name]) for name in sorted(groups)}


def summarize(total, rows, species, years):
    leader = max(species, key=species.get)
    difference = species["Gentoo"] - species["Adelie"]
    ratios = [row["mass"] / row["length"] for row in rows]
    lines = [
        f"Прочитано строк без заголовка: {total}",
        f"Полных пар измерений: {len(rows)}, пропущено: {total - len(rows)}",
        f"Средняя масса: {mean(row['mass'] for row in rows):.2f} г",
        f"Наибольшая средняя масса у вида {leader}",
    ]
    for name, mass in species.items():
        lines.append(f"{name}: {mass:.2f} г")
    for year, mass in years.items():
        lines.append(f"Средняя масса за {year} год: {mass:.2f} г")
    lines.append(f"Разница средних масс (Gentoo − Adelie): {difference:.2f} г")
    lines.append(f"Среднее отношение массы к длине ласта: {mean(ratios):.2f} г/мм")
    return lines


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


def save(fig, ax, path, title, xlabel, ylabel):
    ax.set(title=title, xlabel=xlabel, ylabel=ylabel)
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.2)
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def draw_charts(rows, species, years, folder):
    folder.mkdir(exist_ok=True)
    colors = ["#24618c", "#cc622c", "#138276"]
    fig, ax = plt.subplots()
    ax.plot(list(years), list(years.values()), marker="o", color=colors[0])
    ax.set_xticks(list(years))
    save(fig, ax, folder / "years.png", "Средняя масса по годам", "Год", "Масса, г")

    fig, ax = plt.subplots()
    bars = ax.bar(list(species), list(species.values()), color=colors, width=0.6)
    ax.bar_label(bars, fmt="%.0f", padding=3)
    ax.set_ylim(bottom=0, top=max(species.values()) * 1.12)
    save(fig, ax, folder / "species.png", "Средняя масса по видам", "Вид", "Масса, г")

    fig, ax = plt.subplots()
    ax.hist([r["mass"] for r in rows], bins=range(2500, 6750, 250),
            color=colors[0], edgecolor="white")
    save(fig, ax, folder / "mass.png", "Распределение массы пингвинов",
         "Масса, г", "Число птиц")

    fig, ax = plt.subplots()
    for name, color in zip(species, colors):
        group = [r for r in rows if r["species"] == name]
        ax.scatter([r["length"] for r in group], [r["mass"] for r in group],
                   label=name, color=color, alpha=0.65, s=20)
    ax.legend()
    save(fig, ax, folder / "scatter.png", "Масса и длина ласта",
         "Длина ласта, мм", "Масса, г")


def main():
    total, rows = load_data()
    species = masses_by(rows, "species")
    years = masses_by(rows, "year")
    lines = summarize(total, rows, species, years)
    answers = "\n".join(lines + [""] + numpy_summary(rows)) + "\n"
    print(answers, end="")
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results/answers.txt").write_text(answers, encoding="utf-8")
    draw_charts(rows, species, years, ROOT / "charts")


if __name__ == "__main__":
    main()
