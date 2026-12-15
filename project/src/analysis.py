from statistics import mean

from load_data import ROOT, load_data
from stats_numpy import numpy_summary
from plots import draw_charts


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
