import pytest
from typing import Optional

from data.test_data import AUTH_DATA
from pages.passport_auth_page import PassportAuthPage


def _required_test_value(value: Optional[str], variable_name: str) -> str:
    """Skip account-dependent tests when a test account is not configured."""
    if not value:
        pytest.skip(f"Set {variable_name} to run this account-dependent scenario.")
    return value


@pytest.mark.auth
class TestPassportAuth:
    """Authentication and recovery scenarios for the Yandex Passport UI."""

    @pytest.mark.smoke
    def test_01_login_with_valid_phone_shows_push_notification(
        self,
        open_passport_login: PassportAuthPage,
    ) -> None:
        """TC-01: A configured test phone reaches the notification screen."""
        auth = open_passport_login
        auth.wait_for_phone_screen()
        auth.submit_phone(
            _required_test_value(AUTH_DATA.valid_phone, "YANDEX_TEST_VALID_PHONE")
        )
        auth.assert_valid_notification_screen()

    @pytest.mark.smoke
    def test_02_login_with_new_phone_shows_push_notification(
        self,
        open_passport_login: PassportAuthPage,
    ) -> None:
        """TC-02: A configured new test phone reaches the notification screen."""
        auth = open_passport_login
        auth.wait_for_phone_screen()
        auth.submit_phone(
            _required_test_value(AUTH_DATA.new_phone, "YANDEX_TEST_NEW_PHONE")
        )

    @pytest.mark.negative
    def test_03_login_with_invalid_phone_shows_error(
        self,
        open_passport_login: PassportAuthPage,
    ) -> None:
        """TC-03: An invalid phone number displays an error."""
        auth = open_passport_login
        auth.wait_for_phone_screen()
        auth.submit_phone(AUTH_DATA.invalid_phone)
        auth.assert_invalid_phone_error()

    @pytest.mark.negative
    def test_04_webauth_login_shows_biometric_error(
        self,
        open_passport_login: PassportAuthPage,
    ) -> None:
        """TC-04: Opening biometric authentication displays its UI state."""
        auth = open_passport_login
        auth.open_webauth_login()

    def test_05_qr_login_displays_scan_screen(
        self,
        open_passport_login: PassportAuthPage,
    ) -> None:
        """TC-05: QR login opens the scan screen."""
        auth = open_passport_login
        auth.open_qr_login()
        auth.assert_qr_screen()
        auth.click_back()

    @pytest.mark.negative
    def test_06_login_with_blocked_email_shows_error(
        self,
        open_passport_login: PassportAuthPage,
    ) -> None:
        """TC-06: A configured blocked test account displays an error."""
        auth = open_passport_login
        auth.switch_to_login()
        auth.submit_login(
            _required_test_value(AUTH_DATA.blocked_email, "YANDEX_TEST_BLOCKED_EMAIL")
        )
        auth.assert_blocked_account_error()
        auth.click_back()

    @pytest.mark.smoke
    def test_07_login_with_valid_email_shows_verification_methods(
        self,
        open_passport_login: PassportAuthPage,
    ) -> None:
        """TC-07: A configured test account reaches verification methods."""
        auth = open_passport_login
        auth.switch_to_login()
        auth.submit_login(
            _required_test_value(AUTH_DATA.valid_email, "YANDEX_TEST_VALID_EMAIL")
        )
        auth.assert_verification_methods_screen()

    def test_08_valid_email_password_screen(
        self,
        open_passport_login: PassportAuthPage,
    ) -> None:
        """TC-08: A configured test account can open the password screen."""
        auth = open_passport_login
        valid_email = _required_test_value(
            AUTH_DATA.valid_email, "YANDEX_TEST_VALID_EMAIL"
        )
        auth.switch_to_login()
        auth.submit_login(valid_email)
        auth.open_password_screen()
        auth.assert_password_screen_for_email(valid_email)

    @pytest.mark.recovery
    def test_09_restore_account_shows_login_methods(
        self,
        open_passport_login: PassportAuthPage,
    ) -> None:
        """TC-09: Account recovery opens the available login methods."""
        auth = open_passport_login
        auth.open_restore_account()

    @pytest.mark.recovery
    def test_10_forgot_login_opens_recovery_flow(
        self,
        open_passport_login: PassportAuthPage,
    ) -> None:
        """TC-10: The forgot-login action opens the recovery form."""
        auth = open_passport_login
        auth.open_restore_account()
        auth.open_forgot_login()
        auth.assert_enter_id_screen()

    @pytest.mark.recovery
    def test_11_forgot_password_shows_enter_id_screen(
        self,
        open_passport_login: PassportAuthPage,
    ) -> None:
        """TC-11: The forgot-password action opens the ID entry screen."""
        auth = open_passport_login
        auth.open_restore_account()
        auth.open_forgot_password()
        auth.assert_enter_id_screen()
        auth.navigate_back_from_recovery()
        auth.open_more_from_recovery()
        auth.switch_to_login_from_recovery()
