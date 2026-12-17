from bs4 import BeautifulSoup


html = """
<html>
    <body>
        <div class="product">
            <h1>Игровая мышь</h1>
            <span class="price">15 990 ₸</span>
        </div>
    </body>
</html>
"""

soup = BeautifulSoup(html, "html.parser")

price = soup.select_one(".price")

if price:
    print("Найденная цена:", price.get_text(strip=True))
else:
    print("Цена не найдена")