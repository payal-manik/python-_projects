import requests
from bs4 import BeautifulSoup

search = "weather in indore"
url = f"https://www.google.com/search?&q={search}"

r = requests.get(url)

print(r.text[:1000])

s = BeautifulSoup(r.text, "html.parser")

update = s.find("div", class_="BNeawe")
if update:
    print(update.text)
else:
    print("Weather info not found in the page")