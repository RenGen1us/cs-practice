import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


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
