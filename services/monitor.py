from services.google_sheets import save_to_google_sheets
from services.storage import save_price
from services.telegram_bot import send_message
import csv
import os


FILE_PATH = "prices.csv"


def get_last_price(product):
    if not os.path.exists(FILE_PATH):
        return None

    with open(FILE_PATH, "r", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))

    for row in reversed(rows):
        if row["Товар"] == product:
            return row["Цена"]

    return None


def check_price(product, price):
    old_price = get_last_price(product)

    if old_price is None:
        print(f"Первая проверка: {product} — {price}")

    elif old_price != price:
        message = (
            f"🔔 Изменение цены!\n"
            f"Товар: {product}\n"
            f"Было: {old_price}\n"
            f"Стало: {price}"
        )

        print(message)
        send_message(message)

    else:
        print("Цена не изменилась")

    save_price(product, price)
    save_to_google_sheets(product, price)