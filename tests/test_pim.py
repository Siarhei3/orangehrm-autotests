from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import MainPage
from pages.pim_page import PimPage

options = Options()
options.add_experimental_option(
    "prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }
)

driver = webdriver.Chrome(options=options)
driver.maximize_window()

try:
    main_page = MainPage(driver)
    main_page.open()
    main_page.login("Admin", "admin123")

    pim_page = PimPage(driver)
    pim_page.open_pim()

    txt = pim_page.get_header_text()
    print(txt)
    assert txt == "PIM", f"Ожидался текст 'PIM', но получен '{txt}'"
finally:
    driver.quit()