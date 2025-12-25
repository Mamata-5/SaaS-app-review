from selenium.webdriver.chrome.options import Options
from fake_useragent import UserAgent

def get_stealth_options(proxy=None):
    options = Options()

    # Basic anti-bot flags
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-infobars")
    options.add_argument("--disable-extensions")
    options.add_argument("--start-maximized")

    # Random user-agent
    ua = UserAgent()
    options.add_argument(f"--user-agent={ua.random}")

    # Proxy support (optional)
    if proxy:
        options.add_argument(f"--proxy-server={proxy}")

    return options
