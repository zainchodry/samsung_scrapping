# 📱 Samsung Smartphones Scraper

A Python web scraper that extracts smartphone data (name, rating, price, memory) from [Samsung Pakistan](https://www.samsung.com/pk/smartphones/all-smartphones/) using **Selenium** and **BeautifulSoup**. The scraped data is exported to both **CSV** and **Excel** formats.

---

## 🚀 Features

- **Headless browser scraping** — runs Chrome in the background via Selenium
- **Multi-page support** — automatically paginates through product listings
- **Anti-detection** — randomised delays and custom User-Agent header
- **Dual export** — saves results to `samsung_smartphones.csv` **and** `samsung_smartphones.xlsx`
- **Graceful error handling** — catches exceptions and ensures the browser is closed

---

## 📁 Project Structure

```
samsung_scrapping/
├── samsung.py            # Main scraper script
├── requirements.txt      # Python dependencies
├── .gitignore            # Git ignore rules
└── README.md             # Project documentation (this file)
```

### Output (generated after running)

| File | Format |
|------|--------|
| `samsung_smartphones.csv` | Comma-separated values |
| `samsung_smartphones.xlsx` | Microsoft Excel workbook |

---

## 🛠️ Prerequisites

| Requirement | Version |
|-------------|---------|
| Python | 3.9+ |
| Google Chrome | Latest stable |
| ChromeDriver | Matching your Chrome version |

> **Note:** If you use `selenium >= 4.6`, Selenium Manager will download the correct ChromeDriver automatically — no manual install needed.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/samsung_scrapping.git
cd samsung_scrapping
```

### 2. Create & activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate         # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python samsung.py
```

**Sample output:**

```
Scraping page 1...
  Found 24 products on page 1.
  → Galaxy S25 Ultra | 4.5 | PKR 499,999 | 512GB
  → Galaxy S25+ | 4.3 | PKR 399,999 | 256GB
  ...
✅ Saved 96 products to samsung_smartphones.csv and samsung_smartphones.xlsx
```

---

## 📊 Output Data

Each row contains:

| Column | Description | Example |
|--------|-------------|---------|
| `Name` | Smartphone model name | Galaxy S25 Ultra |
| `Rating` | Customer rating | 4.5 |
| `Price` | Price in PKR | PKR 499,999 |
| `Memory` | Storage capacity | 512GB |

---

## 🧰 Technologies Used

| Technology | Purpose |
|------------|---------|
| [Selenium](https://www.selenium.dev/) | Browser automation & JavaScript rendering |
| [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/) | HTML parsing & element extraction |
| [Pandas](https://pandas.pydata.org/) | Data manipulation & export |
| [Requests](https://docs.python-requests.org/) | HTTP utility |
| [openpyxl](https://openpyxl.readthedocs.io/) | Excel file writing engine |

---

## ⚠️ Disclaimer

This project is intended for **educational purposes only**. Web scraping may violate a website's Terms of Service. Always check and respect the target website's `robots.txt` and ToS before scraping. The authors are not responsible for any misuse.

---

## 📄 License

This project is open-source and available under the [MIT License](https://opensource.org/licenses/MIT).
