# This test case verifies invalid login scenarios on the Saucedemo website.
import sys
sys.path.append("D:/QA/QA Assignment")
from conftest import *
from playwright.sync_api import Page, expect

# Test case to verify invalid login
def test_invalid_login(page:Page):
    login(page, "invalid_user", "not_secret_sauce")
    expect(page).to_have_url(BASE_URL)
    expect_error(page, "Epic sadface: Username and password do not match any user in this service")

# Test case to verify locked out user login
def test_locked_out_user_login(page:Page):
    login(page, "locked_out_user", "secret_sauce")
    expect(page).to_have_url(BASE_URL)
    expect_error(page, "Epic sadface: Sorry, this user has been locked out.")

# Test case to verify login with null username
def test_null_username_login(page:Page):
    login(page, password="secret_sauce")
    expect(page).to_have_url(BASE_URL)
    expect_error(page, "Epic sadface: Username is required")

# Test case to verify login with null password
def test_null_password_login(page:Page):
    login(page, username="standard_user")
    expect(page).to_have_url(BASE_URL)
    expect_error(page, "Epic sadface: Password is required")

# Test case to verify login with null username and password
def test_null_username_and_password_login(page:Page):
    login(page)
    expect(page).to_have_url(BASE_URL)
    expect_error(page, "Epic sadface: Username is required")

