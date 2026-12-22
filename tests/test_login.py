from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import MainPage

options = Options()
options.add_experimental_option(
    "prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }
)

driver = webdriver.Chrome(options=options)

try:
    main_page = MainPage(driver)
    main_page.open()
    main_page.login("Admin", "admin123")

    txt = main_page.get_dashboard_text()
    print(txt)
    assert txt == "Dashboard", f"Ожидался текст 'Dashboard', но получен '{txt}'"
finally:
    driver.quit()