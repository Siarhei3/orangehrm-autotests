from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        self.login_name = (By.CSS_SELECTOR, "[name='username']")
        self.user_password = (By.CSS_SELECTOR, "[name='password']")
        self.login_button = (By.CSS_SELECTOR, "[type='submit']")
        self.dashboard_txt = (
            By.CSS_SELECTOR,
            "h6.oxd-text.oxd-text--h6.oxd-topbar-header-breadcrumb-module"
        )

    def open(self):
        self.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located(self.login_name)).send_keys(
            username
        )
        self.driver.find_element(*self.user_password).send_keys(password)
        self.driver.find_element(*self.login_button).click()

    def get_dashboard_text(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.dashboard_txt)
        ).text