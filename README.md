# Food Delivery App (Basic)

A simple food delivery app built with FastAPI, SQLAlchemy and JWT authentication.
Frontend is plain HTML, CSS and JavaScript.

## Features
- User register and login (JWT)
- View restaurants and their food items
- Add / remove items in cart
- Place order and see order history

## Run
```bash
python -m venv venv
venv\Scripts\activate        # Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```
Open http://127.0.0.1:8000 for the app and http://127.0.0.1:8000/docs for the API docs.

## Project structure
```
main.py            app start, sample data
database.py        database connection
models.py          tables
schemas.py         request / response models
auth.py            password hashing and JWT
routers/           auth, restaurants, cart, orders APIs
frontend/index.html  simple UI
```

## Main APIs
- POST /api/auth/register, POST /api/auth/login
- GET /api/restaurants/, GET /api/restaurants/{id}/foods
- GET /api/cart/, POST /api/cart/, DELETE /api/cart/{id}
- POST /api/orders/, GET /api/orders/
