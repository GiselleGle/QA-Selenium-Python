import pytest
import yaml
import os
from datetime import datetime
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.tasks_page import TasksPage


def _dump_on_fail(driver, tag="fail_complete"):
    """Guarda screenshot y HTML de la página actual en artifacts/ para depuración."""
    os.makedirs("artifacts", exist_ok=True)
    driver.save_screenshot(f"artifacts/{tag}.png")
    with open(f"artifacts/{tag}.html", "w", encoding="utf-8") as f:
        f.write(driver.page_source)
    print(f"[DEBUG] Artifacts guardados en artifacts/{tag}.png y .html")


@pytest.mark.usefixtures("driver")
def test_complete_task(driver):
    # 1) Login
    login_page = LoginPage(driver)
    login_page.load()
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    yaml_path = os.path.join(base_dir, "data", "credentials.yaml")
    with open(yaml_path, "r", encoding="utf-8") as f:
        creds = yaml.safe_load(f)

    login_page.login(
        creds["valid_user"]["username"],
        creds["valid_user"]["password"])
    WebDriverWait(driver, 45).until(EC.url_contains("calendar"))

    # 2) Ir a Tasks
    dashboard = DashboardPage(driver)
    dashboard.go_to_tasks()
    WebDriverWait(driver, 45).until(EC.url_contains("tasks"))
    WebDriverWait(driver, 45).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div.list-items.top")))

    # 3) Crear la tarea
    tasks_page = TasksPage(driver)
    tasks_page.click_new_task()
    task_title = f"Test Task {datetime.now().strftime('%Y%m%d_%H%M%S')}"
    tasks_page.fill_task_form(task_title)
    tasks_page.save_task()
    WebDriverWait(driver, 45).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "div.list-items.top")))

    # Verificación previa usando el nuevo is_task_visible
    assert tasks_page.is_task_visible(task_title), f"No se encontró '{task_title}' en Activas."

    # 4) Completar la tarea (con captura si falla)
    try:
        tasks_page.complete_task(task_title)
    except Exception:
        _dump_on_fail(driver, "complete_task_fail")
        raise

    # 5) Verificar en Completadas usando también is_task_visible
    driver.get("https://secure.simplepractice.com/tasks?completed=true")
    WebDriverWait(driver, 45).until(EC.url_contains("completed=true"))
    assert tasks_page.is_task_visible(task_title), f"La tarea '{task_title}' no aparece en Completadas."
