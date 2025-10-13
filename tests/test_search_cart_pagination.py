import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

BASE_URL = "https://demo-shop.gigalogy.com.bd/"


@pytest.mark.ui
def test_search_product(driver):
    """
    Search for a product and verify search results are displayed correctly.
    """
    driver.get(BASE_URL)

    # Locate search box and perform search
    search_box = driver.find_element(By.ID, "search")
    search_box.send_keys("shorts")
    search_box.send_keys(Keys.RETURN)

    # Verify search result page
    results = driver.find_elements(By.CSS_SELECTOR, ".product-thumb")
    assert len(results) > 0, "❌ No products found in search results"

    # Verify at least one result name contains the keyword
    names = [item.text.lower() for item in driver.find_elements(By.CSS_SELECTOR, ".caption h4 a")]
    assert any("phone" in name for name in names), "❌ Search results do not match the query"


@pytest.mark.ui
def test_add_to_cart(driver):
    """
    Add a product to the cart and verify it appears in the cart dropdown.
    """
    driver.get(BASE_URL)

    # Search for a product first
    search_box = driver.find_element(By.NAME, "search")
    search_box.send_keys("phone")
    search_box.send_keys(Keys.RETURN)
    time.sleep(2)

    # Add first product to cart
    add_buttons = driver.find_elements(By.CSS_SELECTOR, "button[onclick*='cart.add']")
    assert len(add_buttons) > 0, "❌ No 'Add to Cart' buttons found"
    add_buttons[0].click()
    time.sleep(2)

    # Open cart dropdown
    cart_button = driver.find_element(By.ID, "cart")
    cart_button.click()
    time.sleep(2)

    # Verify cart is not empty
    cart_items = driver.find_elements(By.CSS_SELECTOR, ".table-striped tbody tr")
    assert len(cart_items) > 0, "❌ Cart is empty after adding product"

    # Verify product name exists
    product_name = cart_items[0].find_element(By.CSS_SELECTOR, "td.text-left a").text
    assert product_name != "", "❌ Product name not found in cart"


@pytest.mark.ui
def test_pagination(driver):
    """
    Scroll to bottom and verify pagination works correctly.
    """
    driver.get(BASE_URL)

    # Perform a search that yields multiple pages
    search_box = driver.find_element(By.NAME, "search")
    search_box.send_keys("a")  # generic query to get multiple results
    search_box.send_keys(Keys.RETURN)
    time.sleep(2)

    # Scroll to bottom of the page
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    # Find pagination controls
    pagination = driver.find_elements(By.CSS_SELECTOR, ".pagination li a")
    assert len(pagination) > 0, "❌ Pagination controls not found"

    # Click on page 2 (if exists)
    next_page = None
    for page_link in pagination:
        if page_link.text.strip() == "2":
            next_page = page_link
            break

    assert next_page is not None, "❌ Page 2 link not found"
    next_page.click()
    time.sleep(2)

    # Verify page 2 results loaded (URL or active page number changes)
    active_page = driver.find_element(By.CSS_SELECTOR, ".pagination li.active span").text
    assert active_page == "2", "❌ Pagination did not navigate to page 2"

    # Verify products exist on the new page
    products = driver.find_elements(By.CSS_SELECTOR, ".product-thumb")
    assert len(products) > 0, "❌ No products loaded on page 2"
