# 📤 Инструкция по публикации на GitHub

## Шаг 1: Инициализация Git

```bash
git init
git add .
git commit -m "Initial commit: Goh Music v0.1 beta"
```

## Шаг 2: Подключение к GitHub

```bash
git remote add origin https://github.com/devdox-del/Goh-Music.git
git branch -M main
git push -u origin main
```

## Шаг 3: Создание релиза (опционально)

1. Зайдите на https://github.com/devdox-del/Goh-Music
2. Нажмите "Releases" → "Create a new release"
3. Tag: `v0.1.0-beta`
4. Title: `Goh Music Beta v0.1`
5. Description: Первая бета версия с 3 эффектами
6. Нажмите "Publish release"

## Готово! 🎉

Теперь пользователи могут установить библиотеку:

```bash
pip install git+https://github.com/devdox-del/Goh-Music.git
```
