from playwright.sync_api import sync_playwright
import pytest

@pytest.mark.advance
def test_advance():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        browser_context = browser.new_context(viewport={"width": 1280, "height": 720})
        page = browser_context.new_page()
        page.goto("https://www.amazon.in/")

@pytest.mark.mobile
def test_mobile():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        browser_context = browser.new_context(**p.devices["iPhone 12"])
        page = browser_context.new_page()
        page.goto("https://www.amazon.in/")  
        page.wait_for_timeout(5000) 
        
@pytest.mark.network    
def test_network():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        browser_context = browser.new_context()
        page = browser_context.new_page()
        page.goto("https://www.amazon.in/")
        browser_context.set_offline(True)
        page.wait_for_timeout(5000) 