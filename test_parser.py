
from bs4 import BeautifulSoup


def test_price_found():
    html = """
    <html>
        <body>
            <span class="price">15 990 ₸</span>
        </body>
    </html>
    """

    soup = BeautifulSoup(html, "html.parser")
    price = soup.select_one(".price")

    assert price is not None
    assert price.get_text(strip=True) == "15 990 ₸"


def test_price_not_found():
    html = """
    <html>
        <body>
            <h1>Игровая мышь</h1>
        </body>
    </html>
    """

    soup = BeautifulSoup(html, "html.parser")
    price = soup.select_one(".price")

    assert price is None


def test_multiple_prices():
    html = """
    <span class="price">15 990 ₸</span>
    <span class="price">20 000 ₸</span>
    """

    soup = BeautifulSoup(html, "html.parser")
    prices = soup.select(".price")

    assert len(prices) == 2
