from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://the-internet.herokuapp.com/login"

    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON   = (By.CSS_SELECTOR, "button[type='submit']")
    FLASH_MESSAGE  = (By.ID, "flash")
    PAGE_HEADING   = (By.TAG_NAME, "h2")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(self.URL)

    def get_heading(self):
        element = self.wait.until(EC.visibility_of_element_located(self.PAGE_HEADING))
        return element.text

    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located(self.USERNAME_INPUT)).send_keys(username)
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def get_flash_message(self):
        element = self.wait.until(EC.visibility_of_element_located(self.FLASH_MESSAGE))
        return element.text

    def is_on_login_page(self):
        return "/login" in self.driver.current_url
