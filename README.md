# Jumia iPhone Scraper

This project is a simple Python web scraper that fetches **iPhone product names and prices** from the Jumia Egypt website using `requests` and `BeautifulSoup`.

---

## 🔧 Technologies Used

* **Python**
* **requests**
* **BeautifulSoup (bs4)**

---

## 📌 How It Works

1. Sends an HTTP GET request to Jumia’s search page for “iphone”.
2. Parses the HTML using BeautifulSoup.
3. Extracts:

   * Product names
   * Product prices
4. Prints the extracted data to the console.

---

## 🧩 Code Example

```python
import requests
from bs4 import BeautifulSoup

url = "https://www.jumia.com.eg/catalog/?q=iphone"

r = requests.get(url)
soup = BeautifulSoup(r.text, "html.parser")

infos = soup.select("div.info")

for info in infos:
    name = info.select_one("h3.name")
    price = info.select_one("div.prc")
    print(name.text, price.text)
```

---

## ▶️ How to Run

1. Install dependencies:

   ```bash
   pip install requests beautifulsoup4
   ```

2. Run the script:

   ```bash
   python main.py
   ```

---

## ⚠️ Notes

* Web scraping depends on website structure — if Jumia updates their layout, selectors may need adjustment.
* Always respect website terms of service.

---

## 💡 Future Improvements

* Save results to CSV or JSON
* Handle pagination
* Add error handling and logging

---

Happy coding! 🚀
