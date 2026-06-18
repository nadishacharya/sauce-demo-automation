# This test case verifies adding items to the cart on the Saucedemo website.
import sys
sys.path.append("D:/QA/QA Assignment")
from conftest import *
from playwright.sync_api import Page, expect

# Test case to verify adding items to the cart
def test_addToCart(page:Page):
    login(page, "standard_user", "secret_sauce")
    page.get_by_test_id("add-to-cart-sauce-labs-backpack").first.click()

    remove_button = page.get_by_test_id("remove-sauce-labs-backpack").first
    cart_badge = page.get_by_test_id("shopping-cart-badge")

    expect(remove_button).to_be_visible()
    expect(cart_badge).to_be_visible()
    expect(cart_badge).to_have_text("1")
    
    page.get_by_test_id("shopping-cart-link").click()
    expect(page).to_have_url(f"{BASE_URL}cart.html")
    expect(page.get_by_test_id("inventory-item-name").first).to_be_visible()
