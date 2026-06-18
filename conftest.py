# This file is used to define fixtures and helper functions for the test suite.
import pytest
from playwright.sync_api import Page, expect, Playwright, sync_playwright

BASE_URL = "https://www.saucedemo.com/"

# Configure Playwright selectors at module load time before any tests run
"""
    Playwright's get_by_test_id() looks for the `data-testid` attribute
    by default. Sauce Demo uses `data-test` instead.
    This reconfigures it globally for the whole test session.
"""
@pytest.fixture(scope="session", autouse=True)
def configure_selectors(playwright: Playwright):
    # Change the default 'data-testid' to 'data-test'
    playwright.selectors.set_test_id_attribute("data-test")
    
# Helper function to perform login
def login(page: Page, username: str = "", password: str = ""):

    page.goto(BASE_URL)
    page.get_by_test_id("username").fill(username)
    page.get_by_test_id("password").fill(password)
    page.get_by_test_id("login-button").click()

# Helper function to verify error messages
def expect_error(page: Page, message: str):
    expect(page.get_by_text(message)).to_be_visible()