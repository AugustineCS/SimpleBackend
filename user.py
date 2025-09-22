import bcrypt
from flask_restful import Resource, reqparse, fields, marshal_with, abort
from flask_jwt_extended import create_access_token
from models import UserModel, db


class User(Resource):
    """
    Request parsers
    Register a new user
    """
    user_args = reqparse.RequestParser()
    user_args.add_argument('name', type=str, required=True,
                           help="Cannot be null")
    user_args.add_argument('email', type=str, required=True,
                           help="Email cannot be null")
    user_args.add_argument('password', type=str, required=True,
                           help="Password cannot be null")
    userFields = {
        'id': fields.Integer,
        'name': fields.String,
        'email': fields.String
        }

    @marshal_with(userFields)
    def post(self):
        args = self.user_args.parse_args()
        if UserModel.query.filter_by(email=args['email']).first():
            abort(400, message="Email already exists.")
        hash_password = bcrypt.hashpw(args['password'].encode('utf-8'),
                                      bcrypt.gensalt())
        user = UserModel(
            name=args['name'],
            email=args['email'],
            password=hash_password.decode('utf-8')
        )
        db.session.add(user)
        db.session.commit()
        return user, 201


class Login(Resource):
    """
    Request parsers
    User login
    """
    login_args = reqparse.RequestParser()
    login_args.add_argument('email', type=str, required=True,
                            help="Email cannot be null")
    login_args.add_argument('password', type=str, required=True,
                            help="Password cannot be null")

    def post(self):
        args = self.login_args.parse_args()
        user = UserModel.query.filter_by(email=args['email']).first()
        if not user:
            abort(401, message="Invalid email")
        if bcrypt.checkpw(args['password'].encode('utf-8'),
                          user.password.encode('utf-8')):
            access_token = create_access_token(identity=str(user.id))
            return {
                "message": "Login successful",
                "access_token": access_token,
                "user": {"id": user.id, "name": user.name, "email": user.email}
            }, 200
        else:
            abort(401, message="Password doesn't match")
