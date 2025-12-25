from scraper.base_scraper import BaseScraper
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from datetime import datetime
import time

class GetAppScraper(BaseScraper):
    def scrape(self):
        driver = self.setup_driver()
        url = f"https://www.getapp.com/reviews/{self.company}/"
        driver.get(url)
        time.sleep(5)

        while True:
            reviews = driver.find_elements(By.CSS_SELECTOR, "article")

            for review in reviews:
                try:
                    title = review.find_element(By.TAG_NAME, "h3").text
                    body = review.find_element(By.TAG_NAME, "p").text
                    date_text = review.find_element(By.TAG_NAME, "time").get_attribute("datetime")
                    date = datetime.fromisoformat(date_text.split("T")[0])

                    if not self.is_valid_date(date):
                        continue

                    self.reviews.append({
                        "title": title,
                        "review": body,
                        "date": date.strftime("%Y-%m-%d"),
                        "source": "GetApp"
                    })
                except Exception:
                    continue

            try:
                next_btn = driver.find_element(By.CSS_SELECTOR, "a[aria-label='Next']")
                ActionChains(driver).move_to_element(next_btn).click(next_btn).perform()
                time.sleep(4)
            except Exception:
                break

        driver.quit()
        return self.reviews
