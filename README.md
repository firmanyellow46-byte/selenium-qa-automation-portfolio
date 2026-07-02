# Web Automation Testing Portfolio (E-Commerce E2E)

This repository contains a comprehensive automated End-to-End (E2E) testing suite for web applications using **Python**, **Selenium WebDriver**, and **Pytest**. The test cases are mapped sequentially to simulate real user journeys on the *Automation Exercise* platform, incorporating advanced error handling, ad-blocking, and database cleanup mechanisms.

## 📁 Project Structure & Test Scenarios

The suite is divided into three main sequential execution blocks using `@pytest.mark.order`:

### 1. `test_1_registrasi.py` (User Registration Flow)
* **Objective:** Automates the complete new user sign-up workflow.
* **Key Actions:** Handles dynamic form inputs, extracts fields, and validates account creation milestones.
* **Hygiene:** Ensures initial credentials are valid for subsequent tests.

### 2. `test_2_fiturnavigasi.py` (Navigation & UI Validation)
* **Objective:** Verifies core application layout, menu navigation, and text correctness.
* **Key Actions:** Tests header links, categorization elements, and uses robust text assertions (handling hidden characters/spaces safely via `.upper()` and substring evaluation).

### 3. `test_3_alurbelanja.py` (Advanced E-Commerce Core & Cleanup)
* **Objective:** Simulates a heavy transaction workflow under real-world conditions (ad-heavy environment).
* **Key Actions:**
  * **Bulk Cart Looping:** Automatically injects 4 specific clothing items into the cart using high-resilient JavaScript clicks.
  * **URL Bypass Navigation:** Navigates directly via explicit URLs (`/view_cart`, `/checkout`, `/payment`) to bypass intrusive Google Vignette ad interruptions.
  * **Resilient Payment Gateway:** Submits credit card information backed by a **3x Auto-Retry Mechanism** to mitigate network latency and potential timeouts.
  * **Data Cleanup:** Features a 4-second delay visual checkpoint followed by an automated **Delete Account** trigger to maintain database hygiene for continuous integration.

---

## 🛠️ Tech Stack & Architecture

* **Language:** Python 3.x
* **Test Framework:** Pytest (with `pytest-order` plugin)
* **Automation Library:** Selenium WebDriver (Chrome)
* **Design Patterns Used:**
  * Explicit Waits (`WebDriverWait` + `expected_conditions`)
  * JavaScript Execution (`execute_script`) for non-interactable ad-blocked elements
  * Custom DOM Purging utilities (`bersihkan_iklan()`)

---

## 📋 Prerequisites & Installation

1. **Clone the Repository:**
   ```bash
   git clone [https://github.com/USERNAME_KAMU/selenium-qa-automation-portfolio.git](https://github.com/USERNAME_KAMU/selenium-qa-automation-portfolio.git)
   cd selenium-qa-automation-portfolio