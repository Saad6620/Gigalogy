import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

BASE_URL = "https://demo-shop.gigalogy.com.bd/"


@pytest.mark.ui
def test_1_search_product(driver):
    # Step 1: Search for a product → verify search results.
    driver.get(BASE_URL)

    # Handle popup if present
    try:
        skip_button = driver.find_element(By.XPATH, "//button[contains(text(),'スキップ')]")
        if skip_button.is_displayed():
            skip_button.click()
    except exception as e:
        pass

    # Search for a product
    search_box = driver.find_element(By.ID, "search")
    search_box.send_keys("shorts")
    search_box.send_keys(Keys.RETURN)
    time.sleep(5)

    # Verify search results exist
    results = driver.find_elements(By.XPATH, "//span[contains(text(),'¥6,600')]")
    assert len(results) > 0, "No products found in search results."
    print("Search result verified successfully")
    time.sleep(5)


@pytest.mark.ui
def test_2_product_details(driver):
    # Step 2: Browse a product detail page → verify displayed info (name, price, image, review).
    driver.get(BASE_URL)

    search_box = driver.find_element(By.ID, "search")
    search_box.send_keys("tops")
    search_box.send_keys(Keys.RETURN)
    time.sleep(5)

    # Click on the first product
    first_product = driver.find_element(By.XPATH, "//*[@id='__next']/div/main/div/div/div[4]/div/div[1]/article["
                                                  "1]/header/div/button")
    first_product.click()
    time.sleep(5)

    # Verify product detail info
    detail_name = driver.find_element(By.XPATH, "//div[contains(text(),'レディース ')]").text
    price = driver.find_element(By.XPATH, "//span[contains(text(),'¥6,600')]").text
    image = driver.find_element(By.ID, "productGallery")
    # review_tab = driver.find_element(By.XPATH, "")

    assert detail_name, "Product name mismatch on detail page."
    print("Product name verified successfully.")
    assert price != "", "Product price not displayed."
    print("Product price verified successfully.")
    assert image.get_attribute("src") != "", "Product image missing."
    print("Product image verified successfully.")
    # assert review_tab.is_displayed(), "Review tab not visible."

    # Optional review tab
    review_tabs = driver.find_elements(By.CSS_SELECTOR, "#tab-review")
    if review_tabs:
        assert review_tabs[0].is_displayed(), "Review tab found but not visible."
    else:
        pytest.skip("Review tab is not available")


@pytest.mark.ui
def test_3_add_to_cart(driver):
    # Step 3: Add a product to the cart → verify cart increments and contains product.
    driver.get(BASE_URL)
    search_box = driver.find_element(By.ID, "search")
    search_box.send_keys("tops")
    search_box.send_keys(Keys.RETURN)
    time.sleep(2)

    # Click on the first product
    first_product = driver.find_element(By.XPATH, "//*[@id='__next']/div/main/div/div/div[4]/div/div[1]/article["
                                                  "1]/header/div/button")
    first_product.click()
    time.sleep(5)

    # Add first product to cart
    add_buttons = driver.find_elements(By.XPATH, "//*[@id='headlessui-dialog-panel-:r1:']/article/article/div[1]/div["
                                                 "2]/div[1]/div[4]/div/div[1]/button")
    assert add_buttons, "No 'Add to Cart' buttons found."
    add_buttons[0].click()
    time.sleep(5)

    # Open the cart page
    driver.get(BASE_URL)
    cart_icon = driver.find_element(By.XPATH, "//*[@id='__next']/div/main/div/div/button")
    cart_icon.click()
    time.sleep(5)

    # Wait for cart item list to appear
    cart_increment = driver.find_element(By.XPATH, "//span[contains(text(),'6,600')]").text
    product = driver.find_element(By.XPATH, "//p[contains(text(),'¥6,600')]").text

    assert cart_increment, "Can't find cart increment."
    print("Cart increment verified successfully.")
    assert product, "Product not found on cart."
    print("Product on cart verified successfully.")


@pytest.mark.ui
def test_4_pagination(driver):
    # Step 4: Scroll to bottom of result page → verify pagination works.
    driver.get(BASE_URL)

    # Perform a generic search for more results
    search_box = driver.find_element(By.NAME, "search")
    search_box.send_keys("a")
    search_box.send_keys(Keys.RETURN)
    time.sleep(2)

    # Scroll to bottom & load more
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)
    driver.find_element(By.XPATH, "//button[contains(text(),'Load More')]").click()
    time.sleep(2)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)
    driver.find_element(By.XPATH, "//button[contains(text(),'Load More')]").click()
    time.sleep(2)
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    # Verify pagination
    page = driver.find_elements(By.CSS_SELECTOR, "#page")
    if page:
        assert page[0].is_displayed(), "Pagination found but not working."
    else:
        pytest.skip("Pagination is not available")
