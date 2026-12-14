Shop API

A small FastAPI service for viewing products and calculating order quotes.

Endpoints

GET /products — list all products.
GET /products/{product_id} — return one product.
POST /orders/quote — calculate a total from product IDs and quantities.

Scope

Product prices come from a local JSON catalog.
The service calculates quotes but does not save orders or process payments.
The project includes input validation and pytest tests.

Status

The three endpoints work and the tests pass.

Installation

The project was tested with Python 3.10. Git is required.
These instructions are for Windows PowerShell.
Run each command separately.

1. Clone the repository:

    git clone https://github.com/tsvigam/shop-api.git

2. Enter the project folder:

    cd shop-api

3. Create a virtual environment:

    python -m venv .venv

4. Install the dependencies:

    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

Run locally

Run the command from the project's root folder, where the application and catalog files are located.

Start the server with:

    .\.venv\Scripts\python.exe -m uvicorn main:app --reload

Then open the interactive API documentation:
http://127.0.0.1:8000/docs

Stop the server with Ctrl+C.

Run tests

This command runs the full suite from the project root:

    .\.venv\Scripts\python.exe -m pytest -q
