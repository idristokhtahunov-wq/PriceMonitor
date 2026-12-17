from services.parser import get_price
from services.monitor import check_price

product = "GeForce RTX 4060"

with open("product.html", encoding="utf-8") as file:
    html = file.read()

from bs4 import BeautifulSoup

soup = BeautifulSoup(html, "html.parser")
price_element = soup.select_one(".price")

if price_element:
    price = price_element.get_text(strip=True)
    print("Найдена цена:", price)
    check_price(product, price)
else:
    print("Цена не найдена")