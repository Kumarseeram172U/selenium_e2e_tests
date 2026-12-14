import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pathlib import Path
from config.settings import BROWSER,BASE_URL,HEADLESS,get_credentails

@pytest.fixture
def driver():
    options = Options()
    prefs = {
        "credentials_enable_service":False,
        "profile.password_manager_enabled":False,
        "profile.password_manager_leak_detection":False

    }
    options.add_experimental_option("prefs",prefs)
    
    if HEADLESS:
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1920,1080")
    driver=webdriver.Chrome(options=options)
    driver.get(BASE_URL)
    yield driver
    driver.quit()

@pytest.fixture
def logged_in_driver(driver):
    from pages.login_page import LoginPage

    username,password = get_credentails()
    login_page = LoginPage(driver)
    login_page.login(username,password)
    assert login_page.is_login_successful()
    return driver

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    outcome=yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver is None:
            driver=item.funcargs.get("logged_in_driver")

        if driver:
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)
            safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in item.nodeid)
            screenshot_path = (screenshot_dir/f"{safe_name}.png")
            driver.save_screenshot(str(screenshot_path))        
