from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import ChcekoutPage
from pages.login_page import LoginPage

from utils.data_reader import read_json

checkout_data = read_json("checkout_data.json")['valid_checkout']

def start_checkout(driver):
    products = ProductsPage(driver)
    products.add_backpack()
    products.open_cart()
    cart = CartPage(driver)
    cart.checkout()
    return ChcekoutPage(driver)

def test_successful_checkout(logged_in_driver):
    checkout = start_checkout(logged_in_driver)
    checkout.enter_details(**checkout_data)
    checkout.continue_checkout()
    checkout.finish_order()
    assert checkout.confirmation_message()==("Thank you for your order!")

def test_missing_first_name(logged_in_driver):
    checkout = start_checkout(logged_in_driver)
    checkout.enter_details("","seeram","524306")
    checkout.continue_checkout()
    print(checkout.error_message())
    assert "Error: First Name is required" in checkout.error_message()

def test_missing_last_name(logged_in_driver):
    checkout = start_checkout(logged_in_driver)
    checkout.enter_details("kumar","","524306")
    checkout.continue_checkout()
    assert "Error: Last Name is required" in checkout.error_message()

def test_missing_postal_codee(logged_in_driver):
    checkout = start_checkout(logged_in_driver)
    checkout.enter_details("kumar","seeram","")
    checkout.continue_checkout()
    assert "Error: Postal Code is required" in checkout.error_message()

def test_cancel_checkout(logged_in_driver):
    checkout = start_checkout(logged_in_driver)
    checkout.cancel()
    assert "cart.html" in logged_in_driver.current_url

def test_complete_e2e_flow(logged_in_driver):
    products = ProductsPage(logged_in_driver)
    products.add_backpack()
    products.add_bike_light()
    # assert products.cart_count()==2
    products.open_cart()
    cart =CartPage(logged_in_driver)
    assert cart.item_count(expected_count=2)==2
    cart.checkout()
    checkout = ChcekoutPage(logged_in_driver)
    checkout.enter_details(**checkout_data)
    checkout.continue_checkout()
    checkout.finish_order()
    assert checkout.confirmation_message()==("Thank you for your order!")
    login =LoginPage(logged_in_driver)
    login.logout()
    assert login.is_visible(login.LOGIN_BUTTON)