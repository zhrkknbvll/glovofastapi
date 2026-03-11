from pydantic import BaseModel
from typing import Optional, List
from datetime import date, datetime
from .models import UserRole, OrderStatus, CourierStatus


class UserProfileInputSchema(BaseModel):
    username: str
    email: str
    password: str
    phone_number: Optional[str] = None
    role: UserRole = UserRole.client

class UserProfileOutSchema(BaseModel):
    id: int
    username: str
    email: str
    phone_number: Optional[str] = None
    role: UserRole
    date_registered: date


class CategoryInputSchema(BaseModel):
    category_name: str

class CategoryOutSchema(BaseModel):
    id: int
    category_name: str


class StoreInputSchema(BaseModel):
    category_id: int
    store_name: str
    store_image: str
    description: str
    owner_id: int

class StoreOutSchema(BaseModel):
    id: int
    category_id: int
    store_name: str
    store_image: str
    description: str
    owner_id: int
    created_date: date


class ContactInputSchema(BaseModel):
    store_id: int
    contact_name: str
    contact_number: str

class ContactOutSchema(BaseModel):
    id: int
    store_id: int
    contact_name: str
    contact_number: str


class AddressInputSchema(BaseModel):
    store_id: int
    address_name: str

class AddressOutSchema(BaseModel):
    id: int
    store_id: int
    address_name: str


class StoreMenuInputSchema(BaseModel):
    store_id: int
    menu_name: str

class StoreMenuOutSchema(BaseModel):
    id: int
    store_id: int
    menu_name: str


class ProductInputSchema(BaseModel):
    store_id: int
    product_name: str
    product_image: str
    product_description: str
    price: int
    quantity: int

class ProductOutSchema(BaseModel):
    id: int
    store_id: int
    product_name: str
    product_image: str
    product_description: str
    price: int
    quantity: int


class OrderInputSchema(BaseModel):
    client_id: int
    product_id: int
    delivery_address: str
    courier_id: Optional[int] = None

class OrderOutSchema(BaseModel):
    id: int
    client_id: int
    product_id: int
    status: OrderStatus
    delivery_address: str
    courier_id: Optional[int] = None
    created_at: datetime


class CourierProductInputSchema(BaseModel):
    user_id: int
    current_order_id: Optional[int] = None
    courier_status: CourierStatus = CourierStatus.available

class CourierProductOutSchema(BaseModel):
    id: int
    user_id: int
    current_order_id: Optional[int] = None
    courier_status: CourierStatus


class ReviewInputSchema(BaseModel):
    client_id: int
    store_id: Optional[int] = None
    courier_id: Optional[int] = None
    rating: int
    text: str

class ReviewOutSchema(BaseModel):
    id: int
    client_id: int
    store_id: Optional[int] = None
    courier_id: Optional[int] = None
    rating: int
    text: str
    created_date: datetime


class UserLoginSchema(BaseModel):
    username: str
    password: str