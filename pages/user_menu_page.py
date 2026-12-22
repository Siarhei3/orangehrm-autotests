from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class UserMenuPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

        # Правый верхний угол: аватар с именем пользователя
        self.user_dropdown = ".oxd-userdropdown-tab"     # CSS

        # Открытое меню: пункт "Logout"
        self.logout_link = "//a[text()='Logout']"        # XPath

    def logout(self):
        self.wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, self.user_dropdown))).click()
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.logout_link))).click()
        self.wait.until(EC.url_contains("auth/login"))