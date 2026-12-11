from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    USERNAME = (By.ID,'user-name')
    PASSWORD = (By.ID,'password')
    LOGIN_BUTTON = (By.ID,'login-button')

    ERROR = (By.CSS_SELECTOR,"[data-test='error']")
    PRODUCTS_TITLE = (By.CSS_SELECTOR,"[data-test='title']")
    MENU = (By.ID,"react-burger-menu-btn")
    LOGOUT = (By.ID,"logout_sidebar_link")

    def login(self,username,password):
        self.enter_text(self.USERNAME,username)
        self.enter_text(self.PASSWORD,password)
        self.click(self.LOGIN_BUTTON)

    def is_login_successful(self):
        return (self.is_visible(self.PRODUCTS_TITLE) and "inventory.html" in self.driver.current_url)

    def get_error_message(self):
        return self.get_text(self.ERROR)

    def logout(self):
        self.click(self.MENU)
        self.click(self.LOGOUT)