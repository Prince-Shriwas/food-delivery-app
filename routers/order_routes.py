from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import CartItem, Order, OrderItem, User
from schemas import OrderCreate, OrderOut
from auth import get_current_user

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", response_model=OrderOut)
def place_order(data: OrderCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    cart_items = db.query(CartItem).filter(CartItem.user_id == user.id).all()
    if not cart_items:
        raise HTTPException(status_code=400, detail="Cart is empty")

    total = sum(c.food.price * c.quantity for c in cart_items)
    order = Order(user_id=user.id, address=data.address, total=total)
    db.add(order)
    db.commit()
    db.refresh(order)

    # copy cart items into the order, then empty the cart
    for c in cart_items:
        db.add(OrderItem(order_id=order.id, food_name=c.food.name, price=c.food.price, quantity=c.quantity))
        db.delete(c)
    db.commit()
    db.refresh(order)
    return order


@router.get("/", response_model=list[OrderOut])
def my_orders(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Order).filter(Order.user_id == user.id).order_by(Order.id.desc()).all()
