from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class EmployeeListPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

        # Верхнее меню: вкладка "Employee List"
        self.employee_list_tab = "//a[text()='Employee List']"                  # XPath

        # Блок "Employee Information": поле "Employee Id"
        self.employee_id_field = "//label[text()='Employee Id']/../..//input"   # XPath

        # Блок "Employee Information": кнопка "Search"
        self.search_button = "[type='submit']"                                   # CSS

        # Таблица под "Records Found": первая строка
        self.first_record = ".oxd-table-card"                                    # CSS

        self.loader = ".oxd-form-loader"

    def open_list(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.employee_list_tab))).click()
        self.wait.until(EC.url_contains("viewEmployeeList"))

    def search_by_id(self, employee_id):
        id_field = self.wait.until(EC.visibility_of_element_located((By.XPATH, self.employee_id_field)))
        id_field.send_keys(employee_id)

        self.wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, self.loader)))
        self.driver.find_element(By.CSS_SELECTOR, self.search_button).click()

    def get_first_record_text(self, employee_id):
        # Ждём, пока в первой строке таблицы появится наш ID
        self.wait.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, self.first_record), employee_id))
        record = self.driver.find_element(By.CSS_SELECTOR, self.first_record)
        return record.text