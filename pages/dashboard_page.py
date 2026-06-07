from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DashboardPage:

    logout_btn = (By.XPATH, "//button[contains(text(),'Logout')]")

    def __init__(self, driver):
        self.driver = driver

    def logout(self):
        print("Current URL:", self.driver.current_url)
        print("Page Title:", self.driver.title)

        element = self.driver.find_element(*self.logout_btn)
        print("Logout element found:",len(element))
        if len(element) > 0:
            element[0].click()
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.logout_btn)
        ).click()