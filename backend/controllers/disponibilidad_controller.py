from flask import request, jsonify
from flask_jwt_extended import get_jwt_identity

from services.auth_service import AuthService
from services.disponibilidad_service import DisponibilidadService

from utils.exceptions import RecursoNoEncontradoError,ConflictoError



class DisponibilidadController:

    @staticmethod
    def serializar(disponibilidad):

        return {
            'id': disponibilidad.id,
            'fecha': disponibilidad.fecha.isoformat(),
            'hora': disponibilidad.hora.strftime('%H:%M'),
            'habilitada': disponibilidad.habilitada,
            'ocupada': DisponibilidadService.esta_ocupada(
                disponibilidad.id
            )
        }

    @staticmethod
    def listar():

        usuario = AuthService.obtener_usuario(
            get_jwt_identity()
        )

        disponibilidades = DisponibilidadService.listar(
            usuario.rol
        )

        return jsonify([
            DisponibilidadController.serializar(disponibilidad)
            for disponibilidad in disponibilidades
        ]), 200

    @staticmethod
    def obtener(disponibilidad_id):

        usuario = AuthService.obtener_usuario(
            get_jwt_identity()
        )

        try:
            disponibilidad = DisponibilidadService.obtener(
                disponibilidad_id,
                usuario.rol
            )

            return jsonify(
                DisponibilidadController.serializar(
                    disponibilidad
                )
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
            disponibilidad = DisponibilidadService.crear(data)

            return jsonify(
                DisponibilidadController.serializar(
                    disponibilidad
                )
            ), 201

        except ValueError as error:
            return jsonify({'mensaje': str(error)}), 400

        except ConflictoError as error:
            return jsonify({'mensaje': str(error)}), 409

    @staticmethod
    def modificar(disponibilidad_id):

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                'mensaje': 'Debe enviar los datos en formato JSON'
            }), 400

        try:
            disponibilidad = DisponibilidadService.modificar(
                disponibilidad_id,
                data
            )

            return jsonify(
                DisponibilidadController.serializar(
                    disponibilidad
                )
            ), 200

        except ValueError as error:
            return jsonify({'mensaje': str(error)}), 400

        except RecursoNoEncontradoError as error:
            return jsonify({'mensaje': str(error)}), 404

        except ConflictoError as error:
            return jsonify({'mensaje': str(error)}), 409

    @staticmethod
    def eliminar(disponibilidad_id):

        try:
            DisponibilidadService.eliminar(disponibilidad_id)

            return '', 204

        except RecursoNoEncontradoError as error:
            return jsonify({'mensaje': str(error)}), 404

        except ConflictoError as error:
            return jsonify({'mensaje': str(error)}), 409

    @staticmethod
    def generar():

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                'mensaje': 'Debe enviar los datos en formato JSON'
            }), 400

        try:
            disponibilidades = DisponibilidadService.generar(
                data
            )

            cantidad = len(disponibilidades)

            return jsonify({
                'mensaje': 'Generacion de horarios finalizada',
                'cantidad_creada': cantidad
            }), 201 if cantidad > 0 else 200

        except ValueError as error:
            return jsonify({'mensaje': str(error)}), 400

        except ConflictoError as error:
            return jsonify({'mensaje': str(error)}), 409