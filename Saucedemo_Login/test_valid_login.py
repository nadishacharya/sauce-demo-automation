# This test suite verifies the login functionality of the Sauce Demo website.
import sys
sys.path.append("D:/QA/QA Assignment")
from conftest import *
from playwright.sync_api import Page, expect

# Test case to verify valid login
def test_valid_login(page:Page):
    login(page, "standard_user", "secret_sauce")
    expect(page).to_have_url(f"{BASE_URL}inventory.html")

