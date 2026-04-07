# AdNabu QA Assignment

## What I did
This script automates a basic user flow on the store:
- Login using store password
- Search for a product
- Open product page
- Add product to cart

## Tech used
- Python
- Selenium WebDriver

## How to run

1. Install python (if not installed)
2. Install dependency:
   pip install -r requirements.txt

3. Run:
   python test_script.py

## Notes
- Used explicit waits instead of sleep
- Initially tried UI search but it was not stable, so used direct URL approach for search
- Script focuses on reliability rather than over-engineering

## Expected result
Product should get added to cart successfully and message will be printed in console

## Sample Execution
Screenshot of successful execution is included in the repository