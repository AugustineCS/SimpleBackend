from flask import Blueprint
from flask_restful import Resource, Api, reqparse, fields, marshal_with
from flask_jwt_extended import jwt_required
from models import ProductModel, db

product_bp = Blueprint('product', __name__)
api = Api(product_bp)


class Product(Resource):
    """
    Request parser
    Add new product
    Get all products
    """
    product_args = reqparse.RequestParser()
    product_args.add_argument('product_name', type=str, required=True,
                              help="Product name cannot be null")
    product_args.add_argument('product_number', type=str, required=True,
                              help="Product number cannot be null")
    product_args.add_argument('product_cost', type=float, required=True,
                              help="Product cost cannot be null")

    product_fields = {
        'id': fields.Integer,
        'product_name': fields.String,
        'product_number': fields.String,
        'product_cost': fields.Float
    }

    @jwt_required()
    @marshal_with(product_fields)
    def post(self):
        args = self.product_args.parse_args()
        product = ProductModel(
            product_name=args['product_name'],
            product_number=args['product_number'],
            product_cost=args['product_cost']
        )
        db.session.add(product)
        db.session.commit()
        return product, 201

    @jwt_required()
    @marshal_with(product_fields)
    def get(self):
        products = ProductModel.query.all()
        return products, 200


class ProductDelete(Resource):
    """
    Delete product by ID
    """
    @jwt_required()
    def delete(self, product_id):
        product = ProductModel.query.get(product_id)
        if not product:
            return {"error": "Product not found"}, 404
        db.session.delete(product)
        db.session.commit()
        return {"message": f"Product {product_id} deleted successfully"}, 200
