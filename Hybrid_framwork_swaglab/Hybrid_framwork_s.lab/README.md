# Hybrid Selenium Framework — SwagLabs

Ye ek **Page Object Model (POM) based hybrid Selenium framework** hai jo [SauceDemo (SwagLabs)](https://www.saucedemo.com) website par login → add to cart → logout flow ko test karta hai.

## Framework Structure

```
Hybrid_framwork_s.lab/
├── config/
│   └── config.json         # Base URL, credentials, browser config
├── pages/
│   ├── login_page.py        # Login page elements & actions
│   ├── home_page.py         # Product/home page elements & actions
│   └── cart_page.py         # Cart page elements & actions
├── utils/
│   ├── base_driver.py       # Browser driver setup (Chrome/Firefox/Edge)
│   ├── read_config.py       # Reads config.json
│   └── logger.py            # Custom logger
├── tests/
│   └── test_sawglab.py      # Main test case
├── conftest.py               # Pytest fixture for driver setup/teardown
└── requirements.txt
```

## Test Covered

**`test_login_add_to_cart_logout`** — end-to-end flow:
1. Login with valid credentials
2. Add a product to cart
3. Verify cart contains the item
4. Logout

## Design Pattern

Framework **Page Object Model (POM)** follow karta hai — har page ka apna class hai jisme uske elements aur actions defined hain. Isse tests readable aur maintainable rehte hain.

Config-driven hai — browser, base URL, aur credentials `config/config.json` se aate hain, hardcoded nahi hain.

## Setup

```bash
pip install -r requirements.txt
pytest tests/test_sawglab.py -v
```

## Test Cases (Manual)

Detailed manual test cases is Google Sheet mein hain: [SwagLabs Test Cases](https://docs.google.com/spreadsheets/d/1FRJ7orhiZaJs07dcf0ExT8xGIY0Za8janxIh1aba6-c/edit?gid=169369679#gid=169369679) — ya repo mein `TESTCASES.md` file dekhein.

## Known Improvements (Work in Progress)

- Explicit waits (`WebDriverWait`) add karni hai — abhi `time.sleep()` use ho raha hai jo test ko slow banata hai
- Aur test cases add karne hain (invalid login, empty cart validation, etc.)

## Author

Anuradha Vishwakarma — QA/Software Testing seekh rahi hu, ye mera hybrid framework practice project hai.
