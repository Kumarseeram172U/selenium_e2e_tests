import pytest
from pages.login_page import LoginPage
from config.settings import get_credentails
from utils.data_reader import read_json
from utils.logger import get_logger

data = read_json("login_data.json")
logger = get_logger(__name__)

def test_valid_login(driver):
    username,password = get_credentails()
    login = LoginPage(driver)
    logger.info("Starting Valid Login Test")
    login.login(username,password)
    assert login.is_login_successful()
    logger.info("Valid Login Test Successful")

def test_invalid_login(driver):
    credentials = data['invalid_login']
    login = LoginPage(driver)
    login.login(credentials['username'],credentials['password'])
    assert "Username and password do not match" in (login.get_error_message())

def test_locked_user(driver):
    _,password = get_credentails()
    login = LoginPage(driver)
    login.login(data["locked_user"]['username'],password)
    assert "locked out" in login.get_error_message()

@pytest.mark.parametrize("credentials",data["missing_details"])
def test_missing_credentials(driver,credentials):
    login=LoginPage(driver)
    login.login(credentials["username"],credentials["password"])
    assert "required" in login.get_error_message().lower()