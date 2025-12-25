from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
import random
import json
import os
class BaseScraper:
    def __init__(self, company, start_date, end_date, proxies=None):
        from datetime import datetime
        self.company = company.lower().replace(" ", "-")
        self.start_date = datetime.strptime(start_date, "%Y-%m-%d")
        self.end_date = datetime.strptime(end_date, "%Y-%m-%d")
        self.proxies = proxies or []
        self.reviews = []


    def save_json(self, filepath):
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(self.reviews, f, indent=2, ensure_ascii=False)

    def setup_driver(self):
        options = Options()

        options.binary_location = "/usr/bin/chromium"

        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-blink-features=AutomationControlled")

        proxy = random.choice(self.proxies) if self.proxies else None
        if proxy:
            options.add_argument(f"--proxy-server={proxy}")

        service = Service("/usr/bin/chromedriver")

        driver = webdriver.Chrome(service=service, options=options)

        driver.execute_cdp_cmd(
            "Page.addScriptToEvaluateOnNewDocument",
            {
                "source": "Object.defineProperty(navigator,'webdriver',{get:()=>undefined})"
            }
        )

        return driver
