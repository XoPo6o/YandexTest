import os
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class AuthTestData:
    # Configure these values through environment variables.
    # Do not commit real phone numbers, email addresses, or credentials.
    valid_phone: Optional[str] = os.getenv("YANDEX_TEST_VALID_PHONE")
    new_phone: Optional[str] = os.getenv("YANDEX_TEST_NEW_PHONE")
    blocked_email: Optional[str] = os.getenv("YANDEX_TEST_BLOCKED_EMAIL")
    valid_email: Optional[str] = os.getenv("YANDEX_TEST_VALID_EMAIL")

    # Deliberately invalid input; it is not an account identifier.
    invalid_phone: str = "+7 (000) 000-00-00"


AUTH_DATA = AuthTestData()
