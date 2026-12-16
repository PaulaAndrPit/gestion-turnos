from flask import request, jsonify
from flask_jwt_extended import get_jwt_identity

from services.auth_service import AuthService
from services.usuario_service import UsuarioService

from utils.exceptions import RecursoNoEncontradoError, ConflictoError


class UsuarioController:

    @staticmethod
    def serializar(usuario):

        return {
            'id': usuario.id,
            'nombre': usuario.nombre,
            'apellido': usuario.apellido,
            'dni': usuario.dni,
            'numero_preinscripcion': (
                usuario.numero_preinscripcion
            ),
            'email': usuario.email,
            'telefono': usuario.telefono,
            'rol': usuario.rol,
            'activo': usuario.activo
        }

    @staticmethod
    def listar():

        usuarios = UsuarioService.listar()

        return jsonify([
            UsuarioController.serializar(usuario)
            for usuario in usuarios
        ]), 200

    @staticmethod
    def obtener(usuario_id):

        usuario_actual = AuthService.obtener_usuario(
            get_jwt_identity()
        )

        try:

            usuario = UsuarioService.obtener(
                usuario_id,
                usuario_actual
            )

            return jsonify(
                UsuarioController.serializar(usuario)
            ), 200

        except RecursoNoEncontradoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 404

    @staticmethod
    def modificar(usuario_id):

        data = request.get_json(silent=True)

        if not isinstance(data, dict):

            return jsonify({
                'mensaje': 'Debe enviar los datos en formato JSON'
            }), 400

        usuario_actual = AuthService.obtener_usuario(
            get_jwt_identity()
        )

        try:

            usuario = UsuarioService.modificar(
                usuario_id,
                data,
                usuario_actual
            )

            return jsonify(
                UsuarioController.serializar(usuario)
            ), 200

        except ValueError as error:

            return jsonify({
                'mensaje': str(error)
            }), 400

        except PermissionError as error:

            return jsonify({
                'mensaje': str(error)
            }), 403

        except RecursoNoEncontradoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 404

        except ConflictoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 409

    @staticmethod
    def eliminar(usuario_id):

        usuario_actual = AuthService.obtener_usuario(
            get_jwt_identity()
        )

        try:

            UsuarioService.eliminar(
                usuario_id,
                usuario_actual
            )

            return '', 204

        except PermissionError as error:

            return jsonify({
                'mensaje': str(error)
            }), 403

        except RecursoNoEncontradoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 404

        except ConflictoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 409

    @staticmethod
    def reactivar(usuario_id):

        usuario_actual = AuthService.obtener_usuario(
            get_jwt_identity()
        )

        try:

            usuario = UsuarioService.reactivar(
                usuario_id,
                usuario_actual
            )

            return jsonify(
                UsuarioController.serializar(usuario)
            ), 200

        except PermissionError as error:

            return jsonify({
                'mensaje': str(error)
            }), 403

        except RecursoNoEncontradoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 404

    @staticmethod
    def cambiar_password():

        data = request.get_json(silent=True)

        if not isinstance(data, dict):

            return jsonify({
                'mensaje': 'Debe enviar los datos en formato JSON'
            }), 400

        usuario_actual = AuthService.obtener_usuario(
            get_jwt_identity()
        )

        try:

            UsuarioService.cambiar_password(
                data,
                usuario_actual
            )

            return jsonify({
                'mensaje': 'Contraseña modificada correctamente'
            }), 200

        except ValueError as error:

            return jsonify({
                'mensaje': str(error)
            }), 400

        except PermissionError as error:

            return jsonify({
                'mensaje': str(error)
            }), 403