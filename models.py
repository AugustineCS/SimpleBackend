from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()


class UserModel(db.Model):
    """
    User registration table
    """
    __tablename__ = "regester"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(250), nullable=False)

    def __repr__(self):
        return f"user is {self.name}, email is {self.email}"


class ProductModel(db.Model):
    """
    Product table
    """
    __tablename__ = "product"
    id = db.Column(db.Integer, primary_key=True)
    product_name = db.Column(db.String(100), nullable=False)
    product_number = db.Column(db.String(50), nullable=False)
    product_cost = db.Column(db.Float, nullable=False)
