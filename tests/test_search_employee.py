from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import MainPage
from pages.pim_page import PimPage
from pages.add_employee_page import AddEmployeePage
from pages.employee_list_page import EmployeeListPage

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

    # Создаём сотрудника
    add_page = AddEmployeePage(driver)
    add_page.open_form()
    employee_id = add_page.add_employee(first_name, last_name)
    print(f"Employee Id: {employee_id}")

    # Ищем его в списке по Employee Id
    list_page = EmployeeListPage(driver)
    list_page.open_list()
    list_page.search_by_id(employee_id)

    record = list_page.get_first_record_text(employee_id)
    print(record)
    assert last_name in record, f"Фамилия '{last_name}' не найдена в строке: {record}"
finally:
    driver.quit()