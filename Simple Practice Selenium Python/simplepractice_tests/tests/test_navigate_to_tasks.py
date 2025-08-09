import pytest
import yaml
import os
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

@pytest.mark.usefixtures("driver")
def test_navigate_to_tasks(driver):
    login_page = LoginPage(driver)
    login_page.load()

    # Cargar credenciales seguras
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    yaml_path = os.path.join(base_dir, "data", "credentials.yaml")

    with open(yaml_path) as f:
        creds = yaml.safe_load(f)

    login_page.login(
        creds["valid_user"]["username"],
        creds["valid_user"]["password"]
    )

    # Esperar a que termine de cargar el dashboard
    WebDriverWait(driver, 10).until(EC.url_contains("calendar/appointments"))
    dashboard_page = DashboardPage(driver)
    dashboard_page.go_to_tasks()

    # Validar navegación exitosa
    WebDriverWait(driver, 10).until(EC.url_contains("tasks"))
    assert "tasks" in driver.current_url
