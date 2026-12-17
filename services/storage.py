import csv
import os
from datetime import datetime


FILE_PATH = "prices.csv"


def save_price(product, price):
    file_exists = os.path.exists(FILE_PATH)

    with open(FILE_PATH, "a", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["Товар", "Цена", "Дата"])

        writer.writerow([
            product,
            price,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ])

    print(f"Цена сохранена: {product} — {price}")