from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class AddRemovePage:
    URL            = "https://the-internet.herokuapp.com/add_remove_elements/"
    ADD_BUTTON     = (By.CSS_SELECTOR, "button[onclick='addElement()']")
    DELETE_BUTTONS = (By.CSS_SELECTOR, "button.added-manually")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.element_to_be_clickable(self.ADD_BUTTON))

    def add_element(self):
        current = self.count_delete_buttons()
        self.driver.execute_script("addElement()")
        self.wait.until(lambda d: len(d.find_elements(*self.DELETE_BUTTONS)) > current)

    def add_elements(self, count):
        for _ in range(count):
            self.add_element()

    def count_delete_buttons(self):
        return len(self.driver.find_elements(*self.DELETE_BUTTONS))

    def delete_first_element(self):
        current = self.count_delete_buttons()
        buttons = self.wait.until(EC.presence_of_all_elements_located(self.DELETE_BUTTONS))
        self.driver.execute_script("arguments[0].click();", buttons[0])
        self.wait.until(lambda d: len(d.find_elements(*self.DELETE_BUTTONS)) < current)

    def delete_all_elements(self):
        while self.count_delete_buttons() > 0:
            self.delete_first_element()
