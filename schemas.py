from pydantic import BaseModel, ConfigDict


class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


class FoodOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    price: float
    restaurant_id: int


class RestaurantOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    address: str


class RestaurantCreate(BaseModel):
    name: str
    address: str


class FoodCreate(BaseModel):
    name: str
    price: float


class CartAdd(BaseModel):
    food_id: int
    quantity: int = 1


class OrderCreate(BaseModel):
    address: str


class OrderItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    food_name: str
    price: float
    quantity: int


class OrderOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    address: str
    total: float
    status: str
    items: list[OrderItemOut]
