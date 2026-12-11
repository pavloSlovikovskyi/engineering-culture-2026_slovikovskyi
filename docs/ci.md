# Пайплайн

## CI пропускав pull request

У списку подій був тільки push у main. На початковому коміті PR №19 запускалася [перевірка курсу](https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/actions/runs/48837141780), а власний CI не запускався. Додав подію pull_request у [коміті 9c3d18c](https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/commit/9c3d18c), зберігши запуск на push у main.

## Лінтер не отримував код

У job lint бракувало checkout. У [контрольному прогоні](https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/actions/runs/48837317536/job/150167472199) крок налаштування Python упав, а до запуску make lint справа не дійшла. Додав actions/checkout першим кроком цього job.

## Падіння тестів не змінювало статус job test

У тесті відсутнього запису тимчасово змінив очікуваний статус із 404 на 418. У [першому прогоні](https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/actions/runs/48837317536) test був зеленим, хоча build упав на тих самих тестах. Причина — continue-on-error у кроці make test. Прибрав цей параметр і повторив [контрольний прогін із тим самим тестом](https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/actions/runs/48837416086). Після перевірки повернув очікування 404.
