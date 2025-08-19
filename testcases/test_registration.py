import time

from testpages.registration_page import RegistrationPage


class TestRegistration:

    def test_registration(self,setup):
        self.page = setup
        title = self.page.title()
        time.sleep(2)
        print("Page title:", title)
        registration_page = RegistrationPage(self.page)
        registration_page.navigate_registration()


