from flask import Flask
from flask_restful import Api
from flask_jwt_extended import JWTManager
from models import db
from routes import register_routes
from product import product_bp

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['JWT_SECRET_KEY'] = "super-secret-key"


db.init_app(app)
jwt = JWTManager(app)

app.register_blueprint(product_bp)
api = Api(app)
register_routes(api)

# Create tables
with app.app_context():
    db.create_all()


if __name__ == '__main__':
    app.run(debug=True)
