from fastapi import FastAPI
from sqlalchemy.sql.functions import user
from mysite.admin.setup import setup_admin
from mysite.api import users, storemenu, store, review, product, orders, courier_product, contact, category, address,auth
import uvicorn

glovo_app = FastAPI()

glovo_app.include_router(users.user_router)
glovo_app.include_router(category.category_router)
glovo_app.include_router(store.store_router)
glovo_app.include_router(contact.contact_router)
glovo_app.include_router(address.address_router)
glovo_app.include_router(storemenu.menu_router)
glovo_app.include_router(product.product_router)
glovo_app.include_router(orders.order_router)
glovo_app.include_router(courier_product.courier_router)
glovo_app.include_router(review.review_router)
glovo_app.include_router(auth.auth_router)
setup_admin(glovo_app)d






if __name__ == '__main__':
    uvicorn.run(glovo_app, host="127.0.0.1", port=8000)


