from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://secure.simplepractice.com"
        self.email_input = (By.ID, "user_email")
        self.password_input = (By.ID, "user_password")
        self.login_button = (By.ID, "submitBtn")

    def load(self):
        self.driver.get(self.url)

    def login(self, username, password):
        self.driver.find_element(*self.email_input).send_keys(username)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.login_button).click()
