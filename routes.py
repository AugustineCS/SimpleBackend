from user import User, Login
from product import Product, ProductDelete


def register_routes(api):
    api.add_resource(User, '/register')
    api.add_resource(Login, '/login')
    api.add_resource(Product, '/products')
    api.add_resource(ProductDelete, '/products/<int:product_id>')
