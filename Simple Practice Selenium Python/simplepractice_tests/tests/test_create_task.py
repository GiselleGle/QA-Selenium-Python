import pytest
import yaml
import os
import time
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.tasks_page import TasksPage

@pytest.mark.usefixtures("driver")
def test_create_task(driver):
    # Cargar página y loguearse
    login_page = LoginPage(driver)
    login_page.load()

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    yaml_path = os.path.join(base_dir, "data", "credentials.yaml")
    with open(yaml_path) as f:
        creds = yaml.safe_load(f)

    login_page.login(
        creds["valid_user"]["username"],
        creds["valid_user"]["password"])
    WebDriverWait(driver, 45).until(EC.url_contains("calendar"))

    # Navegar a Tasks
    dashboard = DashboardPage(driver)
    dashboard.go_to_tasks()
    WebDriverWait(driver, 35).until(EC.url_contains("tasks"))
    WebDriverWait(driver, 45).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div.list-items.top")))

    # Crear nueva tarea
    tasks_page = TasksPage(driver)
    tasks_page.click_new_task()

    # Nombre único para evitar conflictos entre ejecuciones
    task_title = f"Test Task {datetime.now().strftime('%Y%m%d_%H%M%S')}"

    tasks_page.fill_task_form(task_title)
    tasks_page.save_task()

    # Esperar a que la tarea aparezca en la lista
    WebDriverWait(driver, 45).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div.list-items.top")))

    # Verificar que la tarea esté presente
    #assert tasks_page.is_task_visible(task_title)
    assert tasks_page.is_task_visible(task_title), f"La tarea '{task_title}' no es visible en la lista."
