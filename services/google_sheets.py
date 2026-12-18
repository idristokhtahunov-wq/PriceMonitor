
import gspread
from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent.parent
CREDENTIALS = BASE_DIR / "credentials.json"

SPREADSHEET_ID = "1ZKgLwhUC4Tnw-q7UhHKCMKgTUs6ZTxgURcRikTcvIQY"


def save_to_google_sheets(product, price):
    client = gspread.service_account(
        filename=str(CREDENTIALS)
    )

    spreadsheet = client.open_by_key(SPREADSHEET_ID)
    sheet = spreadsheet.sheet1

    if sheet.cell(1, 1).value != "Товар":
        sheet.append_row(["Товар", "Цена", "Дата"])

    sheet.append_row([
        product,
        price,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ])

    print("Цена добавлена в Google Таблицу!")
