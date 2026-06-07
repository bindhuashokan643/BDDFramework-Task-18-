from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    username = (By.ID, "email")
    password = (By.ID, "password")
    submit = (By.ID, "login-btn")

    def __init__(self, driver):
        self.driver = driver

    def enter_username(self, username):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.username)).send_keys(username)


    def enter_password(self, password):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.password)).send_keys(password)

    def click_login(self):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.submit)).click()

    def is_username_present(self):
        try:
            self.driver.find_element(*self.username)
            return True
        except NoSuchElementException:
            return False

    def is_password_present(self):
        try:
            self.driver.find_element(*self.password)
            return True
        except NoSuchElementException:
            return False