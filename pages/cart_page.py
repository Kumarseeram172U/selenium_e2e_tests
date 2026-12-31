from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage

class CartPage(BasePage):
    ITEMS = (By.CLASS_NAME,"cart_item")
    NAMES = (By.CLASS_NAME,"inventory_item_name")

    CHECKOUT = (By.ID,"checkout")
    CONTINUE = (By.ID,"continue-shopping")
    REMOVE_BACKPACK = (By.ID,"remove-sauce-labs-backpack")

    def item_count(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def item_names(self):
        return [item.text for item in self.driver.find_elements(*self.NAMES)]

    def checkout(self):
        self.click(self.CHECKOUT)
        self.wait.until(lambda d: "checkout-step-one.html" in d.current_url)

    def continue_shopping(self):
        self.click(self.CONTINUE)
        self.wait.until(lambda d: "inventory.html" in d.current_url)

    def remove_backpack(self):
        self.click(self.REMOVE_BACKPACK)
        self.wait.until(lambda d: self.item_count() == 0)
