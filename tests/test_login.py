from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://www.saucedemo.com/"


def _login(driver, username: str, password: str):
    driver.find_element(By.ID, "user-name").clear()
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").clear()
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


def test_login_success_and_logout(driver):
    driver.get(BASE_URL)
    _login(driver, "standard_user", "secret_sauce")

    title = WebDriverWait(driver, 10).until(
        ec.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='title']"))
    )
    assert title.text == "Products"
    assert "inventory.html" in driver.current_url

    driver.find_element(By.ID, "react-burger-menu-btn").click()
    logout = WebDriverWait(driver, 10).until(
        ec.element_to_be_clickable((By.ID, "logout_sidebar_link"))
    )
    logout.click()

    WebDriverWait(driver, 10).until(
        ec.visibility_of_element_located((By.ID, "login-button"))
    )
    assert driver.current_url.rstrip("/") == BASE_URL.rstrip("/")


def test_login_wrong_password(driver):
    driver.get(BASE_URL)
    _login(driver, "standard_user", "wrong_pass")

    error = WebDriverWait(driver, 10).until(
        ec.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )
    assert (
        error.text
        == "Epic sadface: Username and password do not match any user in this service"
    )


def test_login_empty_fields(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "login-button").click()

    error = WebDriverWait(driver, 10).until(
        ec.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )
    assert error.text == "Epic sadface: Username is required"
