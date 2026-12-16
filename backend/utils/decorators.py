from functools import wraps
from flask import jsonify
from flask_jwt_extended import get_jwt_identity
from services.auth_service import AuthService


def rol_requerido(*roles):

    def decorador(funcion):

        @wraps(funcion)
        def wrapper(*args, **kwargs):

            usuario_id = get_jwt_identity()

            try:
                usuario = AuthService.obtener_usuario(usuario_id)

            except PermissionError as error:
                return jsonify({
                    'mensaje': str(error)
                }), 401

            if usuario.rol not in roles:
                return jsonify({
                    'mensaje': 'No tiene permisos para realizar esta operacion'
                }), 403

            return funcion(*args, **kwargs)

        return wrapper

    return decorador