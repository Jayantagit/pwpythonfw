from playwright.sync_api import expect, sync_playwright
import pytest

@pytest.mark.storage
def test_session_storage():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        browser_context = browser.new_context()
        page = browser_context.new_page()
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    
        page.get_by_role("textbox", name="Username").fill("Admin")
        page.get_by_role("textbox", name="Username").press("Tab")
        page.get_by_role("textbox", name="Password").fill("admin123")
        page.get_by_role("button", name="Login").click()
        expect(page.get_by_role("link", name="Admin")).to_be_visible()
        browser_context.storage_state(path="data\\session_storage.json")

@pytest.mark.cookie
def test_cookie():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        browser_context = browser.new_context(storage_state="data\\session_storage.json")
        page = browser_context.new_page()
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
            
        expect(page.get_by_role("link", name="Admin")).to_be_visible()
        cookies = browser_context.cookies()
        print(cookies)
        page.wait_for_timeout(3000)      
