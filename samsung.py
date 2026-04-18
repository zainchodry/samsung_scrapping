import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
import time
import random
import pandas as pd

# ── Chrome options ──────────────────────────────────────────────────────────
options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument(
    "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)
driver = webdriver.Chrome(options=options)

# ── Data container ──────────────────────────────────────────────────────────
data = {
    "Name": [],
    "Rating": [],
    "Price": [],
    "Memory": [],
}

try:
    for page in range(1, 5):
        # FIX 1: Use ?page= instead of &page= (no preceding query param)
        url = f"https://www.samsung.com/pk/smartphones/all-smartphones/?page={page}"
        driver.get(url)
        print(f"Scraping page {page}...")

        # Wait for product cards to load
        time.sleep(random.uniform(3, 5))

        soup = BeautifulSoup(driver.page_source, "html.parser")

        # Select all product cards
        products = soup.select(
            "div.pd21-product-card__item"
        )

        if not products:
            print(f"  No products found on page {page}. Stopping.")
            break

        print(f"  Found {len(products)} products on page {page}.")

        for product in products:
            # FIX 2 & 3: Use select_one on *product* (not soup), one value per card
            name_el = product.select_one("a.pd21-product-card__name")
            rating_el = product.select_one("span.rating__inner")
            price_el = product.select_one("div.price-ux__price-current")
            memory_el = product.select_one("span.option-selector-v2__size-text")

            name = name_el.text.strip() if name_el else "N/A"
            rating = rating_el.text.strip() if rating_el else "N/A"
            price = price_el.text.strip() if price_el else "N/A"
            memory = memory_el.text.strip() if memory_el else "N/A"

            print(f"  → {name} | {rating} | {price} | {memory}")

            data["Name"].append(name)
            data["Rating"].append(rating)
            data["Price"].append(price)
            data["Memory"].append(memory)

    # ── Save results ────────────────────────────────────────────────────────
    df = pd.DataFrame(data)
    if not df.empty:
        df.to_csv("samsung_smartphones.csv", index=False)
        df.to_excel("samsung_smartphones.xlsx", index=False)
        print(f"\n✅ Saved {len(df)} products to samsung_smartphones.csv and samsung_smartphones.xlsx")
    else:
        print("\n⚠️  No data was scraped. Output files were not created.")

except Exception as e:
    print(f"An error occurred: {e}")
finally:
    driver.quit()