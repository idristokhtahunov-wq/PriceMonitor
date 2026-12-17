import requests
from bs4 import BeautifulSoup


def get_page(url):
    response = requests.get(
        url,
        headers={"User-Agent": "PriceMonitor/1.0"},
        timeout=15
    )
    response.raise_for_status()

    return BeautifulSoup(response.text, "html.parser")


def get_price(url, price_selector):
    soup = get_page(url)

    price_element = soup.select_one(price_selector)

    if price_element is None:
        return None

    return price_element.get_text(strip=True)