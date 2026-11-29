# Yandex Passport UI Tests

Python UI automation examples for the Yandex Passport sign-in and account-recovery interface.

The project demonstrates:
- Pytest test organization and custom markers
- Playwright browser automation
- Page Object Model
- Positive, negative, and recovery scenarios
- Browser context configuration for locale, timezone, and viewport

## Tech stack

- Python
- Pytest
- Playwright (Python)
- pytest-playwright

## Test scope

The current suite covers phone and email entry flows, invalid input, QR and WebAuthn entry points, verification-method screens, and account-recovery navigation.

Some scenarios require dedicated test accounts. These values are deliberately not stored in the repository.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
playwright install chromium
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
playwright install chromium
```

## Configure dedicated test accounts

Set environment variables only for test accounts that you own or are explicitly authorized to use.

```bash
export YANDEX_TEST_VALID_PHONE="YOUR_DEDICATED_TEST_PHONE"
export YANDEX_TEST_NEW_PHONE="YOUR_DEDICATED_NEW_TEST_PHONE"
export YANDEX_TEST_BLOCKED_EMAIL="YOUR_DEDICATED_BLOCKED_TEST_EMAIL"
export YANDEX_TEST_VALID_EMAIL="YOUR_DEDICATED_TEST_EMAIL"
```

Account-dependent tests are skipped when the corresponding variable is not configured. Invalid-input and navigation scenarios can still be collected independently.

Do not use personal accounts, commit real phone numbers or email addresses, or put account values in screenshots and CI logs.

## Run tests

```bash
pytest -v
pytest -m smoke -v
pytest -m negative -v
pytest -m recovery -v
```

## CI policy

This suite targets a live third-party authentication interface. Automated live sign-in is not enabled in GitHub Actions: it can trigger anti-abuse protections, verification challenges, or account notifications. The repository uses static validation and test collection in CI; real browser execution should be performed only with dedicated authorized test accounts and a controlled execution plan.

## Security

All account-specific test data must be supplied through environment variables. Keep local `.env` files and credentials out of Git.
