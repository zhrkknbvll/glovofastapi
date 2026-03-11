from .db import Base
from sqlalchemy import Integer, String, ForeignKey, DateTime, Text, Enum, Date
from sqlalchemy.orm import relationship, Mapped, mapped_column
from datetime import datetime, date
from typing import Optional, List
from enum import Enum as PyEnum


class UserRole(str, PyEnum):
    owner = 'owner'
    courier = 'courier'
    client = 'client'


class OrderStatus(str, PyEnum):
    pending = 'pending'
    canceled = 'canceled'
    delivered = 'delivered'


class CourierStatus(str, PyEnum):
    busy = 'busy'
    available = 'available'


class UserProfile(Base):
    __tablename__ = 'profile'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    username: Mapped[str] = mapped_column(String(32), unique=True)
    email: Mapped[str] = mapped_column(String(32), unique=True)
    password: Mapped[str] = mapped_column(String(256), nullable=False)
    phone_number: Mapped[str | None] = mapped_column(String(32), unique=True, nullable=True)
    role: Mapped[UserRole] = mapped_column(Enum(UserRole), default=UserRole.client)
    date_registered: Mapped[date] = mapped_column(Date, default=date.today)
    store_owner: Mapped[List['Store']] = relationship(back_populates='owner',
                                                      cascade='all, delete-orphan')
    order_client: Mapped[List['Order']] = relationship(foreign_keys='Order.client_id',
                                                       back_populates='client',
                                                       cascade='all, delete-orphan')
    order_courier: Mapped[List['Order']] = relationship(foreign_keys='Order.courier_id',
                                                        back_populates='courier')
    courier_profile: Mapped[List['CourierProduct']] = relationship(back_populates='user',
                                                                   cascade='all, delete-orphan')
    client_review: Mapped[List['Review']] = relationship(foreign_keys='Review.client_id',
                                                         back_populates='client',
                                                         cascade='all, delete-orphan')
    courier_review: Mapped[List['Review']] = relationship(foreign_keys='Review.courier_id',
                                                          back_populates='courier')
    user_token: Mapped[List['RefreshToken']] = relationship(back_populates='token_user',
                                                            cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.username}'

class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    token_user: Mapped[UserProfile] = relationship(back_populates='user_token')
    token: Mapped[str] = mapped_column(String(512), unique=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    def __str__(self):
        return f'{self.token_user}, {self.token}'


class Category(Base):
    __tablename__ = 'category'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    category_name: Mapped[str] = mapped_column(String(32), unique=True)
    store_category: Mapped[List['Store']] = relationship(back_populates='category',
                                                         cascade='all, delete-orphan')

    def __str__(self):
        return self.category_name


class Store(Base):
    __tablename__ = 'store'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey('category.id'))
    category: Mapped[Category] = relationship(back_populates='store_category')
    store_name: Mapped[str] = mapped_column(String(32), unique=True)
    store_image: Mapped[str] = mapped_column(String(32))
    description: Mapped[str] = mapped_column(Text)
    owner_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    owner: Mapped[UserProfile] = relationship(back_populates='store_owner')
    created_date: Mapped[date] = mapped_column(Date, default=date.today)
    contact_store: Mapped[List['Contact']] = relationship(back_populates='store',
                                                          cascade='all, delete-orphan')
    address_store: Mapped[List['Address']] = relationship(back_populates='store_address',
                                                          cascade='all, delete-orphan')
    menu_store: Mapped[List['StoreMenu']] = relationship(back_populates='store_menu',
                                                         cascade='all, delete-orphan')
    product_store: Mapped[List['Product']] = relationship(back_populates='store_product',
                                                          cascade='all, delete-orphan')
    store_review: Mapped[List['Review']] = relationship(back_populates='store',
                                                        cascade='all, delete-orphan')

    def __str__(self):
        return self.store_name


class Contact(Base):
    __tablename__ = 'contact'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    store_id: Mapped[int] = mapped_column(ForeignKey('store.id'))
    store: Mapped[Store] = relationship(back_populates='contact_store')
    contact_name: Mapped[str] = mapped_column(String(32))
    contact_number: Mapped[str] = mapped_column(String(32))

    def __str__(self):
        return f'{self.contact_name}, {self.contact_number}'


class Address(Base):
    __tablename__ = 'address'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    store_id: Mapped[int] = mapped_column(ForeignKey('store.id'))
    store_address: Mapped[Store] = relationship(back_populates='address_store')
    address_name: Mapped[str] = mapped_column(String(50))

    def __str__(self):
        return self.address_name


class StoreMenu(Base):
    __tablename__ = 'store_menu'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    store_id: Mapped[int] = mapped_column(ForeignKey('store.id'))
    store_menu: Mapped[Store] = relationship(back_populates='menu_store')
    menu_name: Mapped[str] = mapped_column(String(32))

    def __str__(self):
        return self.menu_name


class Product(Base):
    __tablename__ = 'product'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    store_id: Mapped[int] = mapped_column(ForeignKey('store.id'))
    store_product: Mapped[Store] = relationship(back_populates='product_store')
    product_name: Mapped[str] = mapped_column(String(32))
    product_image: Mapped[str] = mapped_column(String(32))
    product_description: Mapped[str] = mapped_column(Text)
    price: Mapped[int] = mapped_column(Integer)
    quantity: Mapped[int] = mapped_column(Integer)
    product_order: Mapped[List['Order']] = relationship(back_populates='product',
                                                        cascade='all, delete-orphan')

    def __str__(self):
        return self.product_name


class Order(Base):
    __tablename__ = 'order'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    client: Mapped[UserProfile] = relationship(foreign_keys=[client_id], back_populates='order_client')
    product_id: Mapped[int] = mapped_column(ForeignKey('product.id'))
    product: Mapped[Product] = relationship(back_populates='product_order')
    status: Mapped[OrderStatus] = mapped_column(Enum(OrderStatus), default=OrderStatus.pending)
    delivery_address: Mapped[str] = mapped_column(Text)
    courier_id: Mapped[Optional[int]] = mapped_column(ForeignKey('profile.id'), nullable=True)
    courier: Mapped[Optional[UserProfile]] = relationship(foreign_keys=[courier_id], back_populates='order_courier')
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    courier_assignment: Mapped[Optional['CourierProduct']] = relationship(back_populates='current_order')

    def __str__(self):
        return f'{self.client}, {self.product}, {self.status}'


class CourierProduct(Base):
    __tablename__ = 'courier_product'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    user: Mapped[UserProfile] = relationship(back_populates='courier_profile')
    current_order_id: Mapped[Optional[int]] = mapped_column(ForeignKey('order.id'), nullable=True)
    current_order: Mapped[Optional[Order]] = relationship(back_populates='courier_assignment')
    courier_status: Mapped[CourierStatus] = mapped_column(Enum(CourierStatus), default=CourierStatus.available)

    def __str__(self):
        return f'{self.user}, {self.courier_status}'


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, autoincrement=True, primary_key=True)
    client_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    client: Mapped[UserProfile] = relationship(foreign_keys=[client_id], back_populates='client_review')
    store_id: Mapped[Optional[int]] = mapped_column(ForeignKey('store.id'), nullable=True)
    store: Mapped[Optional[Store]] = relationship(back_populates='store_review')
    courier_id: Mapped[Optional[int]] = mapped_column(ForeignKey('profile.id'), nullable=True)
    courier: Mapped[Optional[UserProfile]] = relationship(foreign_keys=[courier_id], back_populates='courier_review')
    rating: Mapped[int] = mapped_column(Integer)
    text: Mapped[str] = mapped_column(Text)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)

    def __str__(self):
        return f'{self.client}, {self.rating}'