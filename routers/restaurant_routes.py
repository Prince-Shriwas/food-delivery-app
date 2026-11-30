from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Restaurant, FoodItem
from schemas import RestaurantOut, RestaurantCreate, FoodOut, FoodCreate

router = APIRouter(prefix="/restaurants", tags=["Restaurants"])


@router.get("/", response_model=list[RestaurantOut])
def get_restaurants(db: Session = Depends(get_db)):
    return db.query(Restaurant).all()


@router.post("/", response_model=RestaurantOut)
def add_restaurant(data: RestaurantCreate, db: Session = Depends(get_db)):
    restaurant = Restaurant(name=data.name, address=data.address)
    db.add(restaurant)
    db.commit()
    db.refresh(restaurant)
    return restaurant


@router.get("/{restaurant_id}/foods", response_model=list[FoodOut])
def get_foods(restaurant_id: int, db: Session = Depends(get_db)):
    return db.query(FoodItem).filter(FoodItem.restaurant_id == restaurant_id).all()


@router.post("/{restaurant_id}/foods", response_model=FoodOut)
def add_food(restaurant_id: int, data: FoodCreate, db: Session = Depends(get_db)):
    if not db.get(Restaurant, restaurant_id):
        raise HTTPException(status_code=404, detail="Restaurant not found")
    food = FoodItem(name=data.name, price=data.price, restaurant_id=restaurant_id)
    db.add(food)
    db.commit()
    db.refresh(food)
    return food
