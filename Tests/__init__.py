xpaths = {
    'continue_button': '//button[text()="Continue shopping"]',
    'search_bar': '//input[@aria-label="Search Amazon.in"]',
    'product_name': '//h2[@aria-label="%s"]',
    'add_to_cart': '//div[contains(@class, "a-section")][div//span[text()="%s"]]//button[@name="submit.addToCart"]',
    'open_cart': '//span[@id="nav-cart-count"]',
    'product_price': '//div[@class="sc-list-item-content"][div//span[contains(text(), "%s")]]//span[contains(@class, "a-price")]'
}
