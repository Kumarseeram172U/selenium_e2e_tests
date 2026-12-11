def test_browser(driver):
    assert "saucedemo.com" in driver.current_url