from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

class CartPage(BasePage):
    ITEMS = (By.CLASS_NAME,"cart_item")
    NAMES = (By.CLASS_NAME,"inventory_item_name")
    CART_LIST = (By.CLASS_NAME,"cart_list")

    CHECKOUT = (By.ID,"checkout")
    CONTINUE = (By.ID,"continue-shopping")
    REMOVE_BACKPACK = (By.ID,"remove-sauce-labs-backpack")

    def item_count(self, expected_count=None):
        self.wait.until(EC.presence_of_element_located(self.CART_LIST))
        if expected_count is not None:
            self.wait.until(lambda driver: len(driver.find_elements(*self.ITEMS)) == expected_count)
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
        self.wait.until(EC.presence_of_element_located(self.CART_LIST))
        self.wait.until(lambda driver: len(driver.find_elements(*self.ITEMS)) == 0)
