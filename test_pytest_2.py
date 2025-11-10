from playwright.sync_api import Page, expect

def test_opn_site(page: Page):
    page.goto("https://hyperskill.org/")
    page.locator("//a[@href='https://hyperskill.org/login?next=/study-plan&utm_source=homepage']").click()
