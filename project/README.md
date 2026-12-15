# Масса пингвинов архипелага Палмер

Автор — RenGen1us.

**Как различается средняя масса пингвинов трёх видов и в каком году средняя масса всей выборки была максимальной?**

Использован [открытый CSV Palmer Penguins](https://github.com/allisonhorst/palmerpenguins/blob/main/inst/extdata/penguins.csv) из проекта [Horst, Hill и Gorman](https://allisonhorst.github.io/palmerpenguins/). Копия хранится в [data/source.csv](data/source.csv). Каждая строка описывает одну птицу. Из 344 строк в двух отсутствуют масса и длина ласта. Они входят в число прочитанных строк. Для всех расчётов и графиков использованы 342 полные пары измерений.

## Запуск из папки project

На macOS или Linux с Python 3 выполните

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install numpy matplotlib
python3 -B src/analysis.py
```

Программа печатает и перезаписывает [ответы](results/answers.txt), затем сохраняет четыре графика. [Выводы](report.md) собраны отдельно.

## Yandex DataLens

[Дашборд «Пингвины Палмера 2007–2009»](https://datalens.ru/xfsyefuceg1yf-pingviny-palmera-2007-2009) · [Верхняя часть](dashboard/dashboard.png) · [Нижняя часть](dashboard/dashboard-years.png)
