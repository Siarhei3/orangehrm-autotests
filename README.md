# OrangeHRM UI + API Autotests

Учебный проект автоматизации тестирования демо-сайта [OrangeHRM](https://opensource-demo.orangehrmlive.com/web/index.php/auth/login).

Тесты проверяют основные пользовательские сценарии (happy path): вход, создание сотрудника, поиск, заполнение формы и выход. Данные дополнительно проверяются через API.

## Стек

- Python 3
- Selenium WebDriver (`WebDriverWait`, `expected_conditions`)
- requests (проверка через API)
- Faker (случайные тестовые данные)

Проект написан без тестовых фреймворков: только чистый Python и проверки через `assert`.

## Структура проекта

```
opensource-demo_autotest/
├── api/
│   └── employee_api.py           # запрос сотрудника через API
├── pages/
│   ├── login_page.py             # страница входа
│   ├── pim_page.py               # раздел PIM
│   ├── add_employee_page.py      # форма создания сотрудника
│   ├── employee_list_page.py     # список и поиск сотрудников
│   ├── personal_details_page.py  # карточка сотрудника
│   └── user_menu_page.py         # меню пользователя, выход
└── tests/
    ├── test_login.py
    ├── test_pim.py
    ├── test_add_employee.py
    ├── test_search_employee.py
    ├── test_personal_details.py
    └── test_logout.py
```

Используется паттерн **Page Object**: локаторы и действия с каждой страницей лежат в отдельном классе в папке `pages`, а тесты в папке `tests` описывают только сценарий.

## Тестовые сценарии

| Тест | Что проверяет |
|---|---|
| `test_login` | Вход под Admin, открывается Dashboard |
| `test_pim` | Переход в раздел PIM через боковое меню |
| `test_add_employee` | Создание сотрудника со случайным именем; имя в карточке совпадает, сотрудник есть на сервере (API) |
| `test_search_employee` | Новый сотрудник находится в списке по Employee Id |
| `test_personal_details` | Выбор значений в выпадающих списках и радиокнопке, сохранение; значение остаётся после обновления страницы |
| `test_logout` | Выход из системы, возврат на страницу входа |

## Что используется в проекте

- **Явные ожидания**: `visibility_of_element_located`, `element_to_be_clickable`, `url_contains`, `text_to_be_present_in_element`, ожидание исчезновения загрузчика.
- **Устойчивые локаторы**: поиск по `name`, `type`, тексту и подписи поля (`label`), без длинных цепочек и динамических классов.
- **Кастомные выпадающие списки**: выбор варианта по тексту через шаблон локатора и `.format()`.
- **Случайные данные**: `Faker` генерирует имя и фамилию для каждого запуска.
- **Проверка через API**: cookies из браузера переносятся в `requests.Session`, данные сотрудника сверяются с UI.
- **`try / finally`**: браузер закрывается, даже если тест упал.

## Установка

```bash
git clone https://github.com/Siarhei3/orangehrm-autotests.git
cd opensource-demo_autotest

python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install selenium requests faker
```

Нужен установленный Google Chrome. Драйвер Selenium скачивает автоматически.

## Запуск

Запускать из корня проекта через `python -m`, чтобы Python нашёл папку `pages`:

```bash
python -m tests.test_login
python -m tests.test_pim
python -m tests.test_add_employee
python -m tests.test_search_employee
python -m tests.test_personal_details
python -m tests.test_logout
```

Если тест прошёл, в консоли выводятся проверенные значения без ошибок. Если упал, выводится `AssertionError` или исключение Selenium с указанием строки.

## Примечания

- Демо-сайт общий для всех пользователей: данные, тема оформления и язык могут меняться, а сервер иногда отвечает медленно. При случайном падении (`TimeoutException`, `Employee Id already exists`) тест стоит запустить повторно.
- Учётные данные `Admin / admin123` публичные и указаны на странице входа демо-сайта.
