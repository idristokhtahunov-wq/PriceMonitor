
# PriceMonitor

Python-проект для отслеживания изменения цен на товары.

## Возможности

- Получение цены со страницы товара.
- Сравнение текущей цены с предыдущей.
- Сохранение истории цен в CSV.
- Запись данных в Google Sheets.
- Уведомления в Telegram при изменении цены.
- Автоматический запуск через Windows Task Scheduler.

## Технологии

- Python 3.12
- Requests
- BeautifulSoup4
- Google Sheets API
- gspread
- Telegram Bot API
- CSV
- Pytest

## Структура проекта

```text
PriceMonitor/
├── services/
│   ├── parser.py
│   ├── storage.py
│   ├── monitor.py
│   ├── telegram_bot.py
│   └── google_sheets.py
├── main.py
├── product.html
├── test_parser.py
├── run.bat
├── .env
├── .gitignore
├── credentials.json
└── README.md
```

## Установка

Установить зависимости:

```bash
python -m pip install requests beautifulsoup4 python-dotenv pytest gspread google-auth
```

## Настройка

1. Создать Telegram-бота через BotFather.
2. Настроить переменные окружения в `.env`.
3. Создать Google Cloud Service Account.
4. Подключить Google Sheets API.
5. Предоставить сервисному аккаунту доступ к таблице.
6. Поместить файл credentials.json в корневую папку проекта.

**Важно:** `.env` и `credentials.json` содержат секретные данные. Их нельзя публиковать на GitHub.

## Запуск

```bash
python main.py
```

## Тестирование

```bash
python -m pytest -v
```

## Результат

PriceMonitor умеет отслеживать изменение цены, сохранять историю и отправлять уведомления в Telegram.

Сейчас для демонстрации используется локальная HTML-страница. Для реальных товаров необходимо использовать источники, разрешающие автоматизированный доступ.
