import pytest
import yaml
import os
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.usefixtures("driver")
def test_successful_login(driver):
    login_page = LoginPage(driver)
    login_page.load()

    # Ruta absoluta para el archivo YAML, mitigando posibles errores de localizacion de .yml
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    yaml_path = os.path.join(base_dir, "data", "credentials.yaml")

    with open(yaml_path) as f:
        creds = yaml.safe_load(f)

    username = creds["valid_user"]["username"]
    password = creds["valid_user"]["password"]

    login_page.login(username, password)

    WebDriverWait(driver, 25).until(EC.url_contains("calendar/appointments"))
    assert "calendar/appointments" in driver.current_url


