# This test case verifies the complete checkout flow on the Saucedemo website.
import sys
sys.path.append("D:/QA/QA Assignment")
from conftest import *
from playwright.sync_api import Page, expect

# Test case to verify the complete checkout flow
def test_checkout_flow(page: Page):
    login(page, "standard_user", "secret_sauce")

    # Add product to cart
    page.get_by_test_id("add-to-cart-sauce-labs-backpack").first.click()
    page.get_by_test_id("shopping-cart-link").click()

    expect(page).to_have_url(f"{BASE_URL}cart.html")
    page.get_by_test_id("checkout").click()

    # Fill in checkout information
    expect(page).to_have_url(f"{BASE_URL}checkout-step-one.html")
    page.get_by_test_id("firstName").fill("John")
    page.get_by_test_id("lastName").fill("Doe")
    page.get_by_test_id("postalCode").fill("44600")
    page.get_by_test_id("continue").click()

    # Verify checkout overview and complete purchase
    expect(page).to_have_url(f"{BASE_URL}checkout-step-two.html")
    expect(page.get_by_test_id("checkout-summary-container")).to_be_visible()
    expect(page.get_by_test_id("finish")).to_be_visible()
    page.get_by_test_id("finish").click()

    # Verify order completion
    expect(page).to_have_url(f"{BASE_URL}checkout-complete.html")
    expect(page.get_by_test_id("complete-header")).to_be_visible()
