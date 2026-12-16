from flask import request, jsonify
from flask_jwt_extended import get_jwt_identity

from services.carrera_service import CarreraService
from services.auth_service import AuthService

from utils.exceptions import RecursoNoEncontradoError, ConflictoError


class CarreraController:

    @staticmethod
    def serializar(carrera):

        return {
            'id': carrera.id,
            'nombre': carrera.nombre,
            'activa': carrera.activa
        }

    @staticmethod
    def listar():

        usuario = AuthService.obtener_usuario(get_jwt_identity())

        carreras = CarreraService.listar(usuario.rol)

        return jsonify([
            CarreraController.serializar(carrera)
            for carrera in carreras
        ]), 200

    @staticmethod
    def obtener(carrera_id):

        usuario = AuthService.obtener_usuario(get_jwt_identity())

        try:
            carrera = CarreraService.obtener(
                carrera_id,
                usuario.rol
            )

            return jsonify(
                CarreraController.serializar(carrera)
            ), 200

        except RecursoNoEncontradoError as error:
            return jsonify({'mensaje': str(error)}), 404

    @staticmethod
    def crear():

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                'mensaje': 'Debe enviar los datos en formato JSON'
            }), 400

        try:
            carrera = CarreraService.crear(data)

            return jsonify(
                CarreraController.serializar(carrera)
            ), 201

        except ValueError as error:
            return jsonify({'mensaje': str(error)}), 400

        except ConflictoError as error:
            return jsonify({'mensaje': str(error)}), 409

    @staticmethod
    def modificar(carrera_id):

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                'mensaje': 'Debe enviar los datos en formato JSON'
            }), 400

        try:
            carrera = CarreraService.modificar(carrera_id, data)

            return jsonify(
                CarreraController.serializar(carrera)
            ), 200

        except ValueError as error:
            return jsonify({'mensaje': str(error)}), 400

        except RecursoNoEncontradoError as error:
            return jsonify({'mensaje': str(error)}), 404

        except ConflictoError as error:
            return jsonify({'mensaje': str(error)}), 409

    @staticmethod
    def eliminar(carrera_id):

        try:
            CarreraService.eliminar(carrera_id)

            return '', 204

        except RecursoNoEncontradoError as error:
            return jsonify({'mensaje': str(error)}), 404