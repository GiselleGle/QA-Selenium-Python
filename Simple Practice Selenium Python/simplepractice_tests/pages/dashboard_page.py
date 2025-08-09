from selenium.webdriver.common.by import By

class DashboardPage:
    def __init__(self, driver):
        self.driver = driver
        self.tasks_link = (By.LINK_TEXT, "Tasks")

    def go_to_tasks(self):
        self.driver.find_element(*self.tasks_link).click()
