from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

class TasksPage:
    def __init__(self, driver):
        self.driver = driver
        self.new_task_button = (By.ID, "ember183")
        self.title_input = (By.ID, "title")
        self.save_button = (By.XPATH, "//button[contains(@class, 'button') and contains(@class, 'primary') and normalize-space(text())='Save']")
        self.task_container = (By.CSS_SELECTOR, "div.list-items.top")
        self.task_blocks = (By.CSS_SELECTOR, "div.list-items.top div[role='button']")  # Cada tarea

    def click_new_task(self):
        self.driver.find_element(*self.new_task_button).click()

    def fill_task_form(self, title):
        self.driver.find_element(*self.title_input).send_keys(title)

    def save_task(self):
        self.driver.find_element(*self.save_button).click()

    def is_task_visible(self, title: str, timeout: int = 15) -> bool:
        wait = WebDriverWait(self.driver, timeout)
        strict_xpath = f"//button[contains(@class,'button-link') and normalize-space(text())='{title}']"
        fuzzy_xpath = f"//button[contains(@class,'button-link') and contains(normalize-space(.), '{title}')]"
        try:
            def _find_button(driver):
                els = driver.find_elements(By.XPATH, strict_xpath)
                if els:
                    return els[0]
                els = driver.find_elements(By.XPATH, fuzzy_xpath)
                return els[0] if els else None

            return wait.until(lambda d: _find_button(d)) is not None
        except Exception:
            return False

    def complete_task(self, title: str, timeout: int = 45):
        wait = WebDriverWait(self.driver, timeout)
        # Sub-esperas más rápidas y con mayor frecuencia de sondeo
        fast_wait_strict = WebDriverWait(self.driver, 5, poll_frequency=0.2)
        fast_wait_fuzzy = WebDriverWait(self.driver, 3, poll_frequency=0.2)

        strict_btn_xpath = f"//button[contains(@class,'button-link') and normalize-space(text())='{title}']"
        fuzzy_btn_xpath = f"//button[contains(@class,'button-link') and contains(normalize-space(.), '{title}')]"

        # --- ENCONTRAR RÁPIDO EL BOTÓN (presencia, no visibilidad) ---
        task_button = None
        try:
            task_button = fast_wait_strict.until(
                EC.presence_of_element_located((By.XPATH, strict_btn_xpath)))
        except Exception:
            pass

        if task_button is None:
            task_button = fast_wait_fuzzy.until(
                EC.presence_of_element_located((By.XPATH, fuzzy_btn_xpath)))

        # 2) Subir al contenedor del list-item
        item = task_button.find_element(By.XPATH, "./ancestor::div[contains(@class,'list-item')]")

        # 3) Localizar el checkbox dentro del label
        checkbox = item.find_element(
            By.XPATH, ".//label[.//input[@type='checkbox']]//input[@type='checkbox']"
        )

        # 4) Scroll + click (normal o JS) —
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'})", checkbox)
        try:
            WebDriverWait(self.driver, 5, poll_frequency=0.2).until(EC.element_to_be_clickable(checkbox))
            checkbox.click()
        except Exception:
            self.driver.execute_script("arguments[0].click();", checkbox)

        # 5) Esperar a que el elemento original desaparezca (confirmación de completado)
        wait.until(EC.staleness_of(task_button))