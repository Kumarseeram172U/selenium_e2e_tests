from pages.products_page import ProductsPage

def test_product_count(logged_in_driver):
    page = ProductsPage(logged_in_driver)
    assert page.product_count() == 6

def test_product_names(logged_in_driver):
    page = ProductsPage(logged_in_driver)
    assert len(page.product_names())==6
    assert all(page.product_names())

def test_sort_low_to_high(logged_in_driver):
    page = ProductsPage(logged_in_driver)
    page.sort('lohi')
    prices = page.product_prices()
    assert prices==sorted(prices)

def test_sort_high_to_low(logged_in_driver):
    page = ProductsPage(logged_in_driver)
    page.sort('hilo')
    prices = page.product_prices()
    assert prices==sorted(prices, reverse=True)

def test_sort_a_to_z(logged_in_driver):
    page = ProductsPage(logged_in_driver)
    page.sort("az")
    names = page.product_names()
    assert names==sorted(names)

def test_sort_z_to_a(logged_in_driver):
    page = ProductsPage(logged_in_driver)
    page.sort("za")
    names = page.product_names()
    assert names==sorted(names,reverse=True)
