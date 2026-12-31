from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage

class ProductsPage(BasePage):
    ITEMS = (By.CLASS_NAME,"inventory_item")
    NAMES = (By.CLASS_NAME,"inventory_item_name")
    PRICES = (By.CLASS_NAME,"inventory_item_price")

    SORT = (By.CLASS_NAME,"product_sort_container")

    BACKPACK = (By.ID,"add-to-cart-sauce-labs-backpack")
    REMOVE_BACKPACK = (By.ID,"remove-sauce-labs-backpack")
    BIKE_LIGHT = (By.ID,"add-to-cart-sauce-labs-bike-light")
    REMOVE_BIKE_LIGHT = (By.ID,"remove-sauce-labs-bike-light")

    CART = (By.CLASS_NAME,"shopping_cart_link")
    BADGE = (By.CLASS_NAME,"shopping_cart_badge")

    def product_count(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def product_names(self):
        return [item.text for item in self.driver.find_elements(*self.NAMES)]

    def product_prices(self):
        return [float(item.text.replace("$","")) for item in self.driver.find_elements(*self.PRICES)]

    def sort(self,Value):
        Select(self.wait.until(lambda d:d.find_element(*self.SORT))).select_by_value(Value)

    def add_backpack(self):
        self.click(self.BACKPACK)
        self.wait.until(EC.presence_of_element_located(self.REMOVE_BACKPACK))

    def remove_backpack(self):
        self.click(self.REMOVE_BACKPACK)
        self.wait.until(lambda d: self.cart_count() == 0)

    def add_bike_light(self):
        self.click(self.BIKE_LIGHT)
        self.wait.until(EC.presence_of_element_located(self.REMOVE_BIKE_LIGHT))

    def cart_count(self):
        badges = self.driver.find_elements(*self.BADGE)
        return int(badges[0].text) if badges else 0

    def open_cart(self):
        self.click(self.CART)
        self.wait.until(EC.url_contains("cart.html"))
