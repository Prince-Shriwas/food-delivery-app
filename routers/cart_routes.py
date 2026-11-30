from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import CartItem, FoodItem, User
from schemas import CartAdd
from auth import get_current_user

router = APIRouter(prefix="/cart", tags=["Cart"])


@router.get("/")
def view_cart(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    items = db.query(CartItem).filter(CartItem.user_id == user.id).all()
    result = []
    total = 0
    for item in items:
        line_total = item.food.price * item.quantity
        total += line_total
        result.append({
            "id": item.id,
            "name": item.food.name,
            "price": item.food.price,
            "quantity": item.quantity,
            "line_total": line_total,
        })
    return {"items": result, "total": total}


@router.post("/")
def add_to_cart(data: CartAdd, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not db.get(FoodItem, data.food_id):
        raise HTTPException(status_code=404, detail="Food not found")
    item = db.query(CartItem).filter(
        CartItem.user_id == user.id, CartItem.food_id == data.food_id
    ).first()
    if item:
        item.quantity += data.quantity  # already in cart, just increase quantity
    else:
        db.add(CartItem(user_id=user.id, food_id=data.food_id, quantity=data.quantity))
    db.commit()
    return {"message": "Added to cart"}


@router.delete("/{item_id}")
def remove_from_cart(item_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    item = db.query(CartItem).filter(CartItem.id == item_id, CartItem.user_id == user.id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item not in cart")
    db.delete(item)
    db.commit()
    return {"message": "Removed"}
