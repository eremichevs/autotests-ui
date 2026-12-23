from playwright.sync_api import expect, sync_playwright

EMAIL_TEXT = "user.name@gmail.com"
USERNAME_TEXT = "username"
PASSWORD_TEXT = "password"


def keybored_type(text: str) -> None:
    for char in text:
        page.keyboard.type(char, delay=300)


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration")

    registration_button = page.get_by_test_id("registration-page-registration-button")
    expect(registration_button).to_be_disabled()

    email_field = page.get_by_test_id("registration-form-email-input").locator("input")
    email_field.focus()
    keybored_type(EMAIL_TEXT)

    username_field = page.get_by_test_id("registration-form-username-input").locator("input")
    username_field.focus()
    keybored_type(USERNAME_TEXT)

    password_filed = page.get_by_test_id("registration-form-password-input").locator("input")
    password_filed.focus()
    keybored_type(PASSWORD_TEXT)

    expect(registration_button).to_be_enabled()

    page.wait_for_timeout(5000)
