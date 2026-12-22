import requests

class EmployeeApi:
    def __init__(self, driver):
        self.base_url = "https://opensource-demo.orangehrmlive.com/web/index.php/api/v2"

        # Переносим cookies из браузера, чтобы сервер считал нас залогиненными
        self.session = requests.Session()
        for cookie in driver.get_cookies():
            self.session.cookies.set(cookie["name"], cookie["value"])

    def find_employee(self, employee_id):
        url = f"{self.base_url}/pim/employees"
        params = {"nameOrId": employee_id}

        response = self.session.get(url, params=params)
        assert response.status_code == 200, f"Код ответа {response.status_code}"

        # Ищем сотрудника с точно таким же ID
        for employee in response.json()["data"]:
            if employee["employeeId"] == employee_id:
                return employee

        return None