# This test suite verifies the login page functionality of the Sauce Demo website.
import sys
sys.path.append("D:/QA/QA Assignment")
from conftest import BASE_URL
from playwright.sync_api import Page, expect

# Test case to check the URL of the login page
def test_verify_login_page(page:Page):
    page.goto(BASE_URL)
    expect(page).to_have_url(BASE_URL)
    expect(page).to_have_title("Swag Labs")
