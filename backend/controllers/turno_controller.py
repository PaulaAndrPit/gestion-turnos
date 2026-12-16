from flask import request, jsonify
from flask_jwt_extended import get_jwt_identity

from services.auth_service import AuthService
from services.turno_service import TurnoService

from utils.exceptions import RecursoNoEncontradoError, ConflictoError


class TurnoController:

    @staticmethod
    def serializar(turno):

        return {
            'id': turno.id,
            'estado': turno.estado,

            'fecha_creacion': (
                turno.fecha_creacion.isoformat()
            ),

            'usuario': {
                'id': turno.usuario.id,
                'nombre': turno.usuario.nombre,
                'apellido': turno.usuario.apellido,
                'dni': turno.usuario.dni,
                'numero_preinscripcion': (
                    turno.usuario.numero_preinscripcion
                )
            },

            'disponibilidad': {
                'id': turno.disponibilidad.id,
                'fecha': (
                    turno.disponibilidad.fecha.isoformat()
                ),
                'hora': (
                    turno.disponibilidad.hora.strftime('%H:%M')
                )
            },

            'carreras': [
                {
                    'id': carrera.id,
                    'nombre': carrera.nombre
                }
                for carrera in turno.carreras
            ]
        }

    @staticmethod
    def listar():

        usuario = AuthService.obtener_usuario(
            get_jwt_identity()
        )

        turnos = TurnoService.listar(usuario)

        return jsonify([
            TurnoController.serializar(turno)
            for turno in turnos
        ]), 200

    @staticmethod
    def obtener(turno_id):

        usuario = AuthService.obtener_usuario(
            get_jwt_identity()
        )

        try:

            turno = TurnoService.obtener(
                turno_id,
                usuario
            )

            return jsonify(
                TurnoController.serializar(turno)
            ), 200

        except RecursoNoEncontradoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 404

    @staticmethod
    def crear():

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                'mensaje': 'Debe enviar los datos en formato JSON'
            }), 400

        usuario = AuthService.obtener_usuario(
            get_jwt_identity()
        )

        try:

            turno = TurnoService.crear(data, usuario)

            return jsonify(
                TurnoController.serializar(turno)
            ), 201

        except ValueError as error:

            return jsonify({
                'mensaje': str(error)
            }), 400

        except RecursoNoEncontradoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 404

        except ConflictoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 409

    @staticmethod
    def modificar(turno_id):

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                'mensaje': 'Debe enviar los datos en formato JSON'
            }), 400

        usuario = AuthService.obtener_usuario(
            get_jwt_identity()
        )

        try:

            turno = TurnoService.modificar(
                turno_id,
                data,
                usuario
            )

            return jsonify(
                TurnoController.serializar(turno)
            ), 200

        except ValueError as error:

            return jsonify({
                'mensaje': str(error)
            }), 400

        except RecursoNoEncontradoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 404

        except ConflictoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 409

    @staticmethod
    def eliminar(turno_id):

        usuario = AuthService.obtener_usuario(
            get_jwt_identity()
        )

        try:

            TurnoService.eliminar(
                turno_id,
                usuario
            )

            return '', 204

        except RecursoNoEncontradoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 404

        except ConflictoError as error:

            return jsonify({
                'mensaje': str(error)
            }), 409