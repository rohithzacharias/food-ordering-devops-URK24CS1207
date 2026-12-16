# RescueBite - Surplus Food Ordering

A simple student project built with Flask, HTML, CSS, and SQLite. Register, log in, browse sample meals, manage a cart, and place demo orders.

## Run locally

From the project folder in PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:5000 and register an account. SQLite tables are created automatically in `instance/food_ordering.db`. Accounts and orders persist; the cart uses the browser session.

Optionally set the `SECRET_KEY` environment variable to a long random value to preserve sessions across restarts. Otherwise a new key is generated at startup.

## Project structure

```text
food-ordering-devops-URK24CS1207/
|-- app.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|-- templates/
|   |-- base.html
|   |-- index.html
|   |-- register.html
|   |-- login.html
|   |-- menu.html
|   |-- cart.html
|   |-- orders.html
|   |-- restaurant.html
|   `-- admin.html
`-- static/
    `-- style.css
```

Generated folders (`venv/`, `instance/`, and `__pycache__/`) are ignored by Git. Existing documentation and diagrams are retained.

## Demo scope

- Passwords are hashed and forms include CSRF protection.
- Customers can view only their own orders.
- The sample menu uses fixed whole-rupee prices in `app.py`.
- Restaurant and admin pages are informational placeholders. Management features and role-based access are future work.
- No real payments, deliveries, inventory tracking, or order status updates are implemented.
- The built-in server is for local development.

## DevOps workflow

![RescueBite DevOps Workflow](diagrams/devops-workflow.png)
