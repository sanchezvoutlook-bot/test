from asyncio import Timeout

from playwright.sync_api import Page, expect

def test_opn_site(page: Page):
    page.goto("https://hyperskill.org/")
    expect(page.locator("//a[@href='https://hyperskill.org/login?next=/study-plan&utm_source=homepage']")).to_be_visible()
    page.locator("//a[@href='https://hyperskill.org/login?next=/study-plan&utm_source=homepage']").click()
    page.locator("//input[@type='email']").fill("starcenkob799@gmail.com")
    page.locator("//input[@type='password']").fill("Sanchez1337228148")
    page.locator("//button[@data-testid]").click()
    expect(page.locator("//div[@class='alert alert-danger']")).to_have_text("Invalid email or/and password.")
    page.locator("//input[@type='email']").fill("starcenkob799@gmail.com")
    page.locator("//input[@type='password']").fill("Sanchez13372281488")
    page.locator("//button[@data-testid]").click()
    expect(page.locator("//h5[contains(text(), 'Python Developer')]")).to_have_text("Python Developer")