from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PersonalDetailsPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

        # Блок "Personal Details": выпадающий список "Nationality"
        self.nationality_dropdown = "//label[text()='Nationality']/../..//div[contains(@class, 'oxd-select-text-input')]"      # XPath

        # Блок "Personal Details": выпадающий список "Marital Status"
        self.marital_status_dropdown = "//label[text()='Marital Status']/../..//div[contains(@class, 'oxd-select-text-input')]"  # XPath

        # Открытый список: вариант с нужным текстом ({} заменится на текст)
        self.dropdown_option = "//div[@role='option']/span[text()='{}']"     # XPath

        # Блок "Personal Details": радиокнопка "Gender" ({} заменится на Male/Female)
        self.gender_radio = "//label[normalize-space()='{}']"                # XPath

        # Блок "Personal Details": кнопка "Save" (первая на странице)
        self.save_button = "[type='submit']"                                 # CSS

        # Всплывающее сообщение внизу слева после сохранения
        self.toast_message = ".oxd-toast"                                    # CSS

        self.loader = ".oxd-form-loader"

    def wait_form_loaded(self):
        self.wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, self.loader)))

    def select_nationality(self, value):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.nationality_dropdown))).click()
        option = self.dropdown_option.format(value)
        self.wait.until(EC.element_to_be_clickable((By.XPATH, option))).click()

    def select_marital_status(self, value):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.marital_status_dropdown))).click()
        option = self.dropdown_option.format(value)
        self.wait.until(EC.element_to_be_clickable((By.XPATH, option))).click()

    def select_gender(self, value):
        gender = self.gender_radio.format(value)
        self.driver.find_element(By.XPATH, gender).click()

    def save(self):
        self.driver.find_element(By.CSS_SELECTOR, self.save_button).click()
        self.wait.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, self.toast_message), "Success"))

    def get_nationality(self):
        self.wait.until(EC.text_to_be_present_in_element((By.XPATH, self.nationality_dropdown), "Russian"))
        return self.driver.find_element(By.XPATH, self.nationality_dropdown).text