from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import MainPage
from pages.pim_page import PimPage
from pages.add_employee_page import AddEmployeePage
from pages.personal_details_page import PersonalDetailsPage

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

    # Создаём сотрудника, после Save открывается его карточка
    add_page = AddEmployeePage(driver)
    add_page.open_form()
    employee_id = add_page.add_employee(first_name, last_name)
    print(f"Employee Id: {employee_id}")

    # Заполняем Personal Details
    details_page = PersonalDetailsPage(driver)
    details_page.wait_form_loaded()
    details_page.select_nationality("Russian")
    details_page.select_marital_status("Single")
    details_page.select_gender("Male")
    details_page.save()

    # Обновляем страницу и проверяем, что значение сохранилось
    driver.refresh()
    details_page.wait_form_loaded()
    nationality = details_page.get_nationality()
    print(nationality)
    assert nationality == "Russian", f"Получено '{nationality}'"
finally:
    driver.quit()