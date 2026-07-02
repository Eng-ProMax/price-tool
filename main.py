import requests
from bs4 import BeautifulSoup
import time

TOKEN = "8904694067:AAFN0MXrhAgEnsMHhpmt6Ucchzso1D05wWo"
CHAT_ID = "8250186711"

def get_price():
    url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    price = soup.find("p", class_="price_color").text
    return price

def send_message(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

old_price = get_price()
send_message(f"بدأ المراقبة! السعر الحالي: {old_price}")

while True:
    time.sleep(60)
    new_price = get_price()
    if new_price != old_price:
        send_message(f"تغير السعر! كان: {old_price} وصار: {new_price}")
        old_price = new_price
