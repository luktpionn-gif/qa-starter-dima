# test_example.py
from playwright.sync_api import sync_playwright

def test_example_com_title():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto("https://example.com")
        assert "Example Domain" in page.title()
        page.click("a")
        assert "iana.org" in page.url
        browser.close()
