from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import MainPage
from pages.pim_page import PimPage
from pages.add_employee_page import AddEmployeePage
from api.employee_api import EmployeeApi

options = Options()
options.add_experimental_option(
    "prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }
)

fake = Faker("en_US")
first_name = fake.first_name()
last_name = fake.last_name()
print(f"Создаём: {first_name} {last_name}")

driver = webdriver.Chrome(options=options)
driver.maximize_window()

try:
    main_page = MainPage(driver)
    main_page.open()
    main_page.login("Admin", "admin123")

    pim_page = PimPage(driver)
    pim_page.open_pim()

    add_page = AddEmployeePage(driver)
    add_page.open_form()

    employee_id = add_page.add_employee(first_name, last_name)
    print(f"Employee Id: {employee_id}")

    name = add_page.get_employee_name(first_name)
    print(name)
    assert name == f"{first_name} {last_name}", f"Получено имя '{name}'"

    # Проверяем через API, что сотрудник есть на сервере
    api = EmployeeApi(driver)
    employee = api.find_employee(employee_id)
    print(employee)

    assert employee is not None, f"Сотрудник {employee_id} не найден через API"
    assert employee["firstName"] == first_name, f"Имя в API: {employee['firstName']}"
    assert employee["lastName"] == last_name, f"Фамилия в API: {employee['lastName']}"
finally:
    driver.quit()
