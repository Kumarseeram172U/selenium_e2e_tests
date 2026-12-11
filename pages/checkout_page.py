from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class ChcekoutPage(BasePage):
    FIRST_NAME = (By.ID,"first-name")
    LAST_NAME = (By.ID,"last-name")
    POSTAL_CODE = (By.ID,"postal-code")

    CONTUNUE = (By.ID,"continue")
    FINISH = (By.ID,"finish")
    CANCEL = (By.ID,"cancel")

    ERROR = (By.CLASS_NAME,"error-message-container")
    CONFIRMATION = (By.CLASS_NAME,"complete-header")

    def enter_details(self,first_name,last_name,postal_code):
        self.enter_text(self.FIRST_NAME,first_name)
        self.enter_text(self.LAST_NAME,last_name)
        self.enter_text(self.POSTAL_CODE,postal_code)

    def continue_checkout(self):
        self.click(self.CONTUNUE)

    def finish_order(self):
            self.click(self.FINISH)   

    def cancel(self):
            self.click(self.CANCEL)
    
    def confirmation_message(self):
            return self.get_text(self.CONFIRMATION)

    def error_message(self):
        return self.get_text(self.ERROR)            

