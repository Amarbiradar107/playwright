from playwright.sync_api import expect


class RegistrationPage:
    def __init__(self,page):
        self.page = page
#     LOCATORS
    ACCOUNT_BUTTON = "//span[normalize-space()='My Account']"
    REGISTER_BUTTON_TEXT = "Register"
    REGISTER_ACCOUNT_TEXT = "//div/h1[text()='Register Account']"

    def navigate_registration(self):
        self.page.locator(self.ACCOUNT_BUTTON).click()
        self.page.get_by_role("link",name=self.REGISTER_BUTTON_TEXT).click()
        text=self.page.locator(self.REGISTER_ACCOUNT_TEXT).text_content()
        assert text == "Register Account", f"Expected 'Register Account', but got '{text}'"














