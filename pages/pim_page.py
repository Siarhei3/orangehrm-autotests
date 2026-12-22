from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PimPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

        self.pim_menu = (By.XPATH, "//span[text()='PIM']")
        self.header_txt = (By.CSS_SELECTOR, "h6.oxd-topbar-header-breadcrumb-module")

    def open_pim(self):
        self.wait.until(EC.element_to_be_clickable(self.pim_menu)).click()
        self.wait.until(EC.url_contains("viewEmployeeList"))

    def get_header_text(self):
        return self.wait.until(EC.visibility_of_element_located(self.header_txt)).text