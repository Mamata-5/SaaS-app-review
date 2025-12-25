from scraper.base_scraper import BaseScraper
from bs4 import BeautifulSoup
from datetime import datetime
import time

class G2Scraper(BaseScraper):
    def scrape(self):
        driver = self.setup_driver()
        page = 1

        while True:
            url = f"https://www.g2.com/products/{self.company}/reviews?page={page}"
            driver.get(url)
            time.sleep(3)

            soup = BeautifulSoup(driver.page_source, "lxml")
            reviews = soup.select("div.paper")

            if not reviews:
                break

            for r in reviews:
                try:
                    date = datetime.fromisoformat(
                        r.select_one("time")["datetime"].replace("Z", "")
                    )

                    if not self.is_valid_date(date):
                        continue

                    self.reviews.append({
                        "source": "G2",
                        "title": r.select_one("h3").text.strip(),
                        "review": r.select_one("p").text.strip(),
                        "date": date.strftime("%Y-%m-%d")
                    })
                except Exception:
                    continue

            page += 1

        driver.quit()
        return self.reviews
