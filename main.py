from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from database import Base, engine, SessionLocal
from models import Restaurant, FoodItem
from routers import auth_routes, restaurant_routes, cart_routes, order_routes

# create all tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Food Delivery App")

app.include_router(auth_routes.router, prefix="/api")
app.include_router(restaurant_routes.router, prefix="/api")
app.include_router(cart_routes.router, prefix="/api")
app.include_router(order_routes.router, prefix="/api")


# Add some sample data the first time the app runs
def add_sample_data():
    db = SessionLocal()
    if db.query(Restaurant).count() == 0:
        r1 = Restaurant(name="Spice Garden", address="Vijay Nagar, Indore")
        r2 = Restaurant(name="Pizza Point", address="Palasia, Indore")
        db.add_all([r1, r2])
        db.commit()
        db.add_all([
            FoodItem(name="Paneer Butter Masala", price=220, restaurant_id=r1.id),
            FoodItem(name="Dal Tadka", price=150, restaurant_id=r1.id),
            FoodItem(name="Butter Naan", price=40, restaurant_id=r1.id),
            FoodItem(name="Margherita Pizza", price=249, restaurant_id=r2.id),
            FoodItem(name="Veg Burger", price=99, restaurant_id=r2.id),
            FoodItem(name="Cold Coffee", price=89, restaurant_id=r2.id),
        ])
        db.commit()
    db.close()


add_sample_data()

# frontend (must be at the end)
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")
