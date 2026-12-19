# Onboarding

## Звіт, який написав я

- Проєкт: https://github.com/100kgtrotila/engineering-culture-2026
- Звіт: https://github.com/100kgtrotila/engineering-culture-2026/issues/57
- Час проходу до першої перешкоди: приблизно 2 секунди.

## Додаткова перевірка запасного проєкту курсу

- Проєкт: https://github.com/LyahovchukSergiy/sensor-log
- Звіт: https://github.com/LyahovchukSergiy/sensor-log/issues/25
- Час проходу до першої перешкоди: приблизно 0,2 хвилини, команда npm ci тривала 9,23 секунди.
- Результат: npm ci завершилася EUSAGE через відсутність lock-файла. Інші розбіжності в порядку збірки, портах і змінній середовища описано у звіті на основі читання Dockerfile та server.js.

## Зауваження про мій README

Звіт: https://github.com/pavloSlovikovskyi/engineering-culture-2026_slovikovskyi/issues/36

1. Додав запуск із коду в PowerShell без make та уточнив перевірку порту в Codespaces.
2. Основна команда запуску контейнера використовує v0.1.1 з APP_ENV=production. Очікувана відповідь /health для релізу та запуску з коду містить версію 0.1.1.
3. Додав команди pytest і Ruff для PowerShell та підсумок перевірок.
