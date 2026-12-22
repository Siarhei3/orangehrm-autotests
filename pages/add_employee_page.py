from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class AddEmployeePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

        # Список сотрудников
        self.add_button = "//button[normalize-space()='Add']"

        # Форма Add Employee
        self.first_name = "[name='firstName']"
        self.last_name = "[name='lastName']"
        self.employee_id = "//label[text()='Employee Id']/../..//input"
        self.save_button = "[type='submit']"
        self.loader = ".oxd-form-loader"

        # Карточка сотрудника (после Save)
        self.employee_name = ".orangehrm-edit-employee-name h6"

    def open_form(self):
        self.wait.until(EC.element_to_be_clickable((By.XPATH, self.add_button))).click()
        self.wait.until(EC.url_contains("addEmployee"))

    def add_employee(self, first_name, last_name):
        self.wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, self.first_name))).send_keys(first_name)
        self.driver.find_element(By.CSS_SELECTOR, self.last_name).send_keys(last_name)

        # Ждём, пока форма загрузится
        self.wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, self.loader)))

        # Читаем Employee Id из поля
        id_field = self.driver.find_element(By.XPATH, self.employee_id)
        employee_id = id_field.get_attribute("value")

        self.driver.find_element(By.CSS_SELECTOR, self.save_button).click()
        self.wait.until(EC.url_contains("viewPersonalDetails"))
        return employee_id

    def get_employee_name(self, first_name):
        # Ждём до 20 секунд, пока в заголовке появится имя сотрудника
        self.wait.until(
        EC.text_to_be_present_in_element((By.CSS_SELECTOR, self.employee_name),first_name))
        name = self.driver.find_element(By.CSS_SELECTOR, self.employee_name)
        return name.text