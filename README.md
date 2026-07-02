# QA Automation Portfolio

![Tests](https://github.com/visnjicm/qa-portfolio/actions/workflows/tests.yml/badge.svg)

Automated test suite covering UI (Selenium) and API (requests) testing, built with pytest and run automatically in CI on every push via GitHub Actions.

**Why this exists:** a demonstration of test automation practices — Page Object Model, data-driven tests, fixtures, CI integration — rather than just a course exercise.

## What's tested

- **UI (`tests/test_login.py`):** login flow against [saucedemo.com](https://www.saucedemo.com/), including a successful login and four parametrized invalid-login scenarios (locked-out account, wrong password, missing username, missing password), using the Page Object Model to separate locators/actions from test logic.
- **API (`tests/test_api.py`):** GET/POST requests against a public REST sandbox, checking status codes and response payloads.

## Tech stack

Python · pytest · Selenium 4 · requests · GitHub Actions

## Project structure

```
qa-portfolio/
├── .github/workflows/tests.yml   # CI pipeline
├── pages/
│   └── login_page.py             # Page Object for the login page
├── tests/
│   ├── test_login.py             # UI tests
│   └── test_api.py               # API tests
├── conftest.py                   # shared fixtures (webdriver setup/teardown)
├── pytest.ini
└── requirements.txt
```

## Running locally

```bash
pip install -r requirements.txt
pytest
```

This opens a visible Chrome window by default. In CI, tests run headless automatically (controlled by the `CI` environment variable in `conftest.py`).

An HTML report is generated at `report.html` after each run.

## Notes

- Built against [saucedemo.com](https://www.saucedemo.com/), a site maintained specifically for Selenium/automation practice.
- API tests run against [reqres.in](https://reqres.in), a public REST API sandbox.
