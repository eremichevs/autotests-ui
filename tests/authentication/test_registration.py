import pytest

from pages.authentication.registration_page import RegistrationPage
from pages.dashboard.dashboard_page import DashboardPage


@pytest.mark.registration
@pytest.mark.regression
class TestRegistration:
    @pytest.mark.parametrize(
        "email, username, password", [("user.name@gmail.com", "username", "password")], ids=lambda param: f"'{param}'"
    )
    def test_successful_registration(
        self,
        registration_page: RegistrationPage,
        dashboard_page: DashboardPage,
        email: str,
        username: str,
        password: str,
    ):
        registration_page.visit_page(
            "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/registration"
        )
        registration_page.registration_form.fill(email=email, username=username, password=password)
        registration_page.click_registration_button()
        dashboard_page.toolbar_view.check_visible()
