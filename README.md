# Smart Inventory and Sales Management System

BCA final-year project using Python, Flask and MySQL.

## Features
- Dashboard: product count, stock count, supplier count and today's sales
- Product and category management
- Supplier management
- Purchase entry increases stock
- Sales entry checks stock and decreases stock
- Reports: sales total, purchase total and stock valuation
- Low-stock alerts

## Setup (Windows)
1. Install Python 3.10+ and MySQL Server / MySQL Workbench.
2. Open `schema.sql` in MySQL Workbench and execute it.
3. In `app.py`, replace `YOUR_MYSQL_PASSWORD` with your local MySQL password.
4. Open this folder in VS Code terminal.
5. Run `py -m venv venv`
6. Run `venv\\Scripts\\activate`
7. Run `pip install -r requirements.txt`
8. Run `python app.py`
9. Visit `http://127.0.0.1:5000`.

Do not upload database passwords or real personal data to GitHub. This is a local academic demo starter; public deployment needs additional security and production configuration.
