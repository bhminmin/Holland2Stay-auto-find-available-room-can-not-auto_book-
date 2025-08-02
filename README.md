# Holland2Stay Auto Booker (Playwright-based)

This is a semi-automated Python script for monitoring and navigating to **bookable rooms** on the [Holland2Stay](https://holland2stay.com) platform using [Playwright](https://playwright.dev/) .
---

## ⚠️ Disclaimer

> ❗ **This script does NOT auto-book a room.**
>
> It **automatically detects** listings labeled as **"Book directly"**, opens their detail pages, and attempts to locate the "Book Now" button.
>
> However, due to potential CAPTCHA, two-step booking flows, or anti-bot mechanisms, the **actual booking must be completed manually** by the user.

---

## 🔧 Features

- Periodically checks for "Book directly" rooms.
- Opens detail page automatically via Playwright when a room is found.
- Supports both:
  - **Command-line mode**
  - **Graphical GUI mode (Tkinter)**

---

## ✅ Requirements

- Python 3.11
- Install dependencies:

```bash
pip install playwright schedule
playwright install
```

---
## 💻 How to use 
- CLI(Command Line Mode)
Edit your login credentials and filter preference directly in the script:
``` bash
EMAIL = "your@email.com"
PASSWORD = "yourPassword"
CITY_FILTER = "Maastricht" 
BUILDING_FILTER = None
```
Run the script:
``` bash
python auto_book.py
```
---
## 💡 What it does?
* Logs in to https://tenant.holland2stay.com
* Visits the residences listing page
* Scans all rooms for "Book directly" labels
* Opens the first match and tries to locate the "Book" button
---
## Important notes
* This script does not bypass login, so you must provide your actual credentials.
* It uses a fixed URL pattern to list residences filtered by city. You may modify the url inside the script for other cities/buildings.
* Personal filters and credentials must be configured manually in the script or GUI fields.
* Auto-booking is not guaranteed due to potential dynamic rendering, captchas, or changes in site structure.
