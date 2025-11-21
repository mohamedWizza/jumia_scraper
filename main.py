import requests
from bs4 import BeautifulSoup



url = "https://www.jumia.com.eg/catalog/?q=iphone"



r = requests.get(url)
soup = BeautifulSoup(r.text, "html.parser")



infos  = soup.select("div.info")


for info in infos:
    name = info.select_one("h3.name")
    price=info.select_one("div.prc")
    print(name.text ,price.text)





