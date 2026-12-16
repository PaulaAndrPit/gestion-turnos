from flask import request, jsonify
from services.auth_service import AuthService
from flask_jwt_extended import get_jwt_identity


class AuthController:

    @staticmethod
    def registrar():

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                'mensaje': 'Debe enviar los datos en formato JSON'
            }), 400

        try:
            usuario = AuthService.registrar(data)

            return jsonify({
                'mensaje': 'Usuario registrado correctamente',
                'usuario': {
                    'id': usuario.id,
                    'nombre': usuario.nombre,
                    'apellido': usuario.apellido,
                    'email': usuario.email,
                    'rol': usuario.rol
                }
            }), 201

        except ValueError as error:
            return jsonify({
                'mensaje': str(error)
            }), 400
    
    @staticmethod
    def login():

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                'mensaje': 'Debe enviar los datos en formato JSON'
            }), 400

        try:
            resultado = AuthService.login(data)

            return jsonify(resultado), 200

        except ValueError as error:
            return jsonify({
                'mensaje': str(error)
            }), 400

        except PermissionError as error:
            return jsonify({
                'mensaje': str(error)
            }), 401
    
    @staticmethod
    def me():

        usuario_id = get_jwt_identity()

        try:
            usuario = AuthService.obtener_usuario(usuario_id)

            return jsonify({
                'id': usuario.id,
                'nombre': usuario.nombre,
                'apellido': usuario.apellido,
                'dni': usuario.dni,
                'numero_preinscripcion': usuario.numero_preinscripcion,
                'email': usuario.email,
                'telefono': usuario.telefono,
                'rol': usuario.rol,
                'activo': usuario.activo
            }), 200

        except PermissionError as error:
            return jsonify({
                'mensaje': str(error)
            }), 401
            
    @staticmethod
    def refresh():

        usuario_id = get_jwt_identity()

        try:
            access_token = AuthService.refresh(usuario_id)

            return jsonify({
                'access_token': access_token
            }), 200

        except PermissionError as error:
            return jsonify({
                'mensaje': str(error)
            }), 401