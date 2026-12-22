from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.login_page import MainPage
from pages.user_menu_page import UserMenuPage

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

    txt = main_page.get_dashboard_text()
    print(txt)
    assert txt == "Dashboard", f"Ожидался текст 'Dashboard', но получен '{txt}'"

    # Выходим из системы
    user_menu = UserMenuPage(driver)
    user_menu.logout()

    print(driver.current_url)
    assert "auth/login" in driver.current_url, f"Не вышли из системы: {driver.current_url}"
finally:
    driver.quit()