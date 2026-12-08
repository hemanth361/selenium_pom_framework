from selenium import webdriver

from utils.config import Config

# Drivers are resolved by Selenium Manager (built into Selenium 4.6+), which matches the
# installed browser version. webdriver-manager was removed: since Chrome 115 it can
# return THIRD_PARTY_NOTICES.chromedriver instead of the binary and break every run.

# Chrome's password-breach popup ("Change your password") appears on demo-site logins
# and covers the page, so the password manager and leak detection are switched off.
_CHROME_PREFS = {
    "credentials_enable_service": False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False,
}


class DriverFactory:
    @staticmethod
    def get_driver() -> webdriver.Remote:
        browser = Config.BROWSER.lower()
        headless = Config.HEADLESS

        if browser in ("chrome", "edge"):
            options = webdriver.ChromeOptions() if browser == "chrome" else webdriver.EdgeOptions()
            if headless:
                options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--disable-dev-shm-usage")
            options.add_argument("--window-size=1920,1080")
            options.add_experimental_option("prefs", _CHROME_PREFS)
            driver = webdriver.Chrome(options=options) if browser == "chrome" else webdriver.Edge(options=options)

        elif browser == "firefox":
            options = webdriver.FirefoxOptions()
            if headless:
                options.add_argument("--headless")
            driver = webdriver.Firefox(options=options)

        else:
            raise ValueError(f"Unsupported browser: {browser}. Use chrome, firefox, or edge.")

        driver.implicitly_wait(Config.IMPLICIT_WAIT)
        if not headless:
            driver.maximize_window()  # headless already uses --window-size
        return driver
