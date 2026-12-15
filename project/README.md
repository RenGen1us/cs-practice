# Масса пингвинов архипелага Палмер

Автор — RenGen1us.

**Как различается средняя масса пингвинов трёх видов и в каком году средняя масса всей выборки была максимальной?**

Использован [открытый CSV Palmer Penguins](https://github.com/allisonhorst/palmerpenguins/blob/main/inst/extdata/penguins.csv) из проекта [Horst, Hill и Gorman](https://allisonhorst.github.io/palmerpenguins/). Копия хранится в [data/source.csv](data/source.csv). Каждая строка описывает одну птицу. Из 344 строк в двух отсутствуют масса и длина ласта. Они входят в число прочитанных строк. Для всех расчётов и графиков использованы 342 полные пары измерений.

## Запуск из папки project

На macOS или Linux с Python 3 выполните

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 src/analysis.py
```

Программа печатает и перезаписывает [ответы](results/answers.txt), затем сохраняет четыре графика. [Выводы](report.md) собраны отдельно.

| Средняя масса по годам | Средняя масса по видам |
|---|---|
| ![Годы](charts/years.png) | ![Виды](charts/species.png) |
| ![Гистограмма массы](charts/mass.png) | ![Длина ласта и масса](charts/scatter.png) |

## Как работает NumPy

В [stats_numpy.py](src/stats_numpy.py) выражение `values > values.mean()` сравнивает каждую массу со средним. Получается массив из 342 значений True или False. Выражение `values[values > values.mean()]` оставляет только массы со значением True. Длина результата равна 149. Срез `table[:3, :2]` показывает первые три строки и оба столбца таблицы измерений.

## Yandex DataLens

[Пингвины Палмера 2007–2009](https://datalens.ru/xfsyefuceg1yf-pingviny-palmera-2007-2009) · [Поля и проверка результатов](dashboard/README.md)

Дашборд сохранён. Публичный доступ пока не подтверждён.

| Доли видов, фильтры и таблица | Средняя масса по видам и годам |
|---|---|
| [![Верхняя часть дашборда](dashboard/dashboard.png)](dashboard/dashboard.png) | [![Нижняя часть дашборда](dashboard/dashboard-years.png)](dashboard/dashboard-years.png) |
