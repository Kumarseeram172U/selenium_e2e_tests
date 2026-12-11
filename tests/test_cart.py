from pages.products_page import ProductsPage
from pages.cart_page import CartPage

def test_add_backpack(logged_in_driver):
    page = ProductsPage(logged_in_driver)
    page.add_backpack()
    assert page.cart_count() == 1

def test_add_multiple_products(logged_in_driver):
    page = ProductsPage(logged_in_driver)
    page.add_backpack()
    page.add_bike_light()
    assert page.cart_count() == 2

def test_remove_backpack(logged_in_driver):
    page = ProductsPage(logged_in_driver)
    page.add_backpack()
    page.remove_backpack()
    assert page.cart_count() == 0


def test_cart_product_name(logged_in_driver):
    products = ProductsPage(logged_in_driver)
    products.add_backpack()
    products.open_cart()
    cart = CartPage(logged_in_driver)
    assert "Sauce Labs Backpack" in cart.item_names()

def test_remove_from_cart(logged_in_driver):
    products = ProductsPage(logged_in_driver)
    products.add_backpack()
    products.open_cart()
    cart = CartPage(logged_in_driver)
    cart.remove_backpack()
    assert cart.item_count()==0

def test_continue_shopping(logged_in_driver):
    products = ProductsPage(logged_in_driver)
    products.open_cart()
    cart = CartPage(logged_in_driver)
    cart.continue_shopping()
    assert "inventory.html" in logged_in_driver.current_url



