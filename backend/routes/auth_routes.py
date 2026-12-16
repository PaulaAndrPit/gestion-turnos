from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from controllers.auth_controller import AuthController
from utils.decorators import rol_requerido

auth_bp = Blueprint(
    'auth',
    __name__,
    url_prefix='/api/auth'
)


@auth_bp.route('/register', methods=['POST'])
def registrar():
    return AuthController.registrar()

@auth_bp.route('/login', methods=['POST'])
def login():
    return AuthController.login()

@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def me():
    return AuthController.me()

@auth_bp.route('/refresh', methods=['POST'])
@jwt_required(refresh=True)
def refresh():
    return AuthController.refresh()

