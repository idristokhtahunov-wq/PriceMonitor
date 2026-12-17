# PriceMonitor

Python-проект для автоматического отслеживания изменения цен на товары.

## Возможности

- Получение цены со страницы товара.
- Сравнение текущей цены с предыдущей.
- Сохранение истории цен в CSV.
- Отправка уведомлений в Telegram при изменении цены.
- Автоматический запуск через Windows Task Scheduler.
- Тестирование с помощью pytest.

## Технологии

- Python 3.12
- Requests
- BeautifulSoup4
- python-dotenv
- Pytest
- Telegram Bot API

## Установка

Клонируйте репозиторий:

```bash
git clone https://github.com/idristokhtahunov-wq/PriceMonitor.git
cd PriceMonitor
```

Установите зависимости:

```bash
python -m pip install requests beautifulsoup4 python-dotenv pytest
```

## Настройка Telegram

Создайте файл `.env` в корневой папке проекта:

```env
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id
```

Не публикуйте файл `.env` и не передавайте токен другим людям.

## Запуск

```bash
python main.py
```

## Тестирование

```bash
python -m pytest -v
```

## Хранение данных

История цен сохраняется в файл `prices.csv`.

## Текущий статус

Проект находится в стадии разработки. Для демонстрации парсинга используется локальная HTML-страница `product.html`. Подключение Google Sheets и поддержка реальных источников цен планируются в следующих версиях.

## Автор

Учебный проект PriceMonitor.