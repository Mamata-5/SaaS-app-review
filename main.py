import argparse
from scraper.g2_scraper import G2Scraper
from scraper.capterra_scraper import CapterraScraper
from scraper.getapp_scraper import GetAppScraper

SCRAPERS = {
    "g2": G2Scraper,
    "capterra": CapterraScraper,
    "getapp": GetAppScraper
}

PROXIES = [
    # Optional
    # "http://user:pass@ip:port"
]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--company", required=True)
    parser.add_argument("--source", required=True, choices=SCRAPERS.keys())
    parser.add_argument("--start_date", required=True)
    parser.add_argument("--end_date", required=True)

    args = parser.parse_args()

    scraper = SCRAPERS[args.source](
        args.company,
        args.start_date,
        args.end_date,
        proxies=PROXIES
    )

    scraper.scrape()
    scraper.save_json(f"output/{args.company}_{args.source}.json")
    print("Scraping completed successfully")

if __name__ == "__main__":
    main()
