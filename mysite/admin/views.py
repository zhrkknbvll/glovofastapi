from mysite.database.models import UserProfile, RefreshToken, Category, Store,Contact, Address, StoreMenu, Product,Order, CourierProduct, Review

from sqladmin import ModelView


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.id, UserProfile.username, UserProfile.email, UserProfile.role]

class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [RefreshToken.id, RefreshToken.user_id, RefreshToken.created_at]

class CategoryAdmin(ModelView, model=Category):
    column_list = [Category.id, Category.category_name]

class StoreAdmin(ModelView, model=Store):
    column_list = [Store.id, Store.store_name, Store.owner_id, Store.created_date]

class ContactAdmin(ModelView, model=Contact):
    column_list = [Contact.id, Contact.contact_name, Contact.contact_number, Contact.store_id]

class AddressAdmin(ModelView, model=Address):
    column_list = [Address.id, Address.address_name, Address.store_id]

class StoreMenuAdmin(ModelView, model=StoreMenu):
    column_list = [StoreMenu.id, StoreMenu.menu_name, StoreMenu.store_id]

class ProductAdmin(ModelView, model=Product):
    column_list = [Product.id, Product.product_name, Product.price, Product.quantity]

class OrderAdmin(ModelView, model=Order):
    column_list = [Order.id, Order.client_id, Order.product_id, Order.status]

class CourierProductAdmin(ModelView, model=CourierProduct):
    column_list = [CourierProduct.id, CourierProduct.user_id, CourierProduct.courier_status]

class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id, Review.client_id, Review.rating, Review.text]