from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SecureAreaPage:
    FLASH_MESSAGE  = (By.ID, "flash")
    LOGOUT_BUTTON  = (By.CSS_SELECTOR, "a.button.secondary.radius")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def get_flash_message(self):
        element = self.wait.until(EC.visibility_of_element_located(self.FLASH_MESSAGE))
        return element.text

    def is_logout_button_present(self):
        try:
            element = self.wait.until(EC.visibility_of_element_located(self.LOGOUT_BUTTON))
            return element.is_displayed()
        except Exception:
            return False

    def logout(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_BUTTON)).click()

    def is_on_secure_page(self):
        return "/secure" in self.driver.current_url
