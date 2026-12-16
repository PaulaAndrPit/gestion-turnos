from datetime import datetime, timedelta

from sqlalchemy.exc import IntegrityError

from models import Turno

from repositories.turno_repository import TurnoRepository
from repositories.usuario_repository import UsuarioRepository
from repositories.carrera_repository import CarreraRepository
from repositories.disponibilidad_repository import DisponibilidadRepository

from services.disponibilidad_service import DisponibilidadService

from utils.exceptions import RecursoNoEncontradoError, ConflictoError


class TurnoService:

    @staticmethod
    def validar_id(valor):

        if type(valor) is not int or valor <= 0:
            raise ValueError(
                'El identificador debe ser un entero positivo'
            )

        return valor

    @staticmethod
    def validar_carreras(carreras_ids):

        if not isinstance(carreras_ids, list) or not carreras_ids:
            raise ValueError(
                'Debe seleccionar al menos una carrera'
            )

        carreras = []
        ids_procesados = set()

        for carrera_id in carreras_ids:

            TurnoService.validar_id(carrera_id)

            if carrera_id in ids_procesados:
                raise ValueError(
                    'No puede seleccionar carreras repetidas'
                )

            carrera = CarreraRepository.obtener_por_id(
                carrera_id
            )

            if not carrera or not carrera.activa:
                raise ValueError(
                    f'La carrera {carrera_id} no esta disponible'
                )

            carreras.append(carrera)
            ids_procesados.add(carrera_id)

        return carreras

    @staticmethod
    def validar_disponibilidad(disponibilidad_id):

        TurnoService.validar_id(disponibilidad_id)

        disponibilidad = (
            DisponibilidadRepository.obtener_por_id(
                disponibilidad_id,
                bloquear=True
            )
        )

        if not disponibilidad:
            raise RecursoNoEncontradoError(
                'La disponibilidad no existe'
            )

        if not disponibilidad.habilitada:
            raise ConflictoError(
                'El horario se encuentra deshabilitado'
            )

        fecha_hora = datetime.combine(
            disponibilidad.fecha,
            disponibilidad.hora
        )

        if fecha_hora <= DisponibilidadService.ahora():
            raise ConflictoError(
                'El horario seleccionado ya transcurrio'
            )

        if DisponibilidadRepository.esta_ocupada(
            disponibilidad.id
        ):
            raise ConflictoError(
                'El horario seleccionado ya esta ocupado'
            )

        return disponibilidad

    @staticmethod
    def validar_anticipacion(turno):

        fecha_hora = datetime.combine(
            turno.disponibilidad.fecha,
            turno.disponibilidad.hora
        )

        diferencia = (
            fecha_hora - DisponibilidadService.ahora()
        )

        if diferencia < timedelta(hours=24):
            raise ConflictoError(
                'Debe realizar la operacion con al menos '
                '24 horas de anticipacion'
            )

    @staticmethod
    def validar_pendiente(turno):

        if turno.estado != 'pendiente':
            raise ConflictoError(
                'Solamente se pueden modificar turnos pendientes'
            )

    @staticmethod
    def listar(usuario):

        if usuario.rol == 'administrador':
            return TurnoRepository.listar()

        return TurnoRepository.listar(usuario.id)

    @staticmethod
    def obtener(turno_id, usuario, bloquear=False):

        turno = TurnoRepository.obtener_por_id(
            turno_id,
            bloquear=bloquear
        )

        if not turno:
            raise RecursoNoEncontradoError(
                'El turno no existe'
            )

        if (
            usuario.rol != 'administrador'
            and turno.usuario_id != usuario.id
        ):
            raise RecursoNoEncontradoError(
                'El turno no existe'
            )

        return turno

    @staticmethod
    def crear(data, usuario):

        try:
            usuario = UsuarioRepository.obtener_por_id(usuario.id,bloquear=True)

            if not usuario or not usuario.activo:

                raise ConflictoError('El usuario no se encuentra activo')
            
            if TurnoRepository.obtener_pendiente(usuario.id):
                raise ConflictoError('El aspirante ya tiene un turno pendiente')

            carreras = TurnoService.validar_carreras(data.get('carreras_ids'))


            disponibilidad = (
                TurnoService.validar_disponibilidad(
                    data.get('disponibilidad_id')
                )
            )

            turno = Turno(
                usuario_id=usuario.id,
                disponibilidad_id=disponibilidad.id,
                estado='pendiente',
                carreras=carreras
            )

            return TurnoRepository.guardar(turno)

        except IntegrityError:

            TurnoRepository.rollback()

            raise ConflictoError(
                'El aspirante ya tiene un turno pendiente '
                'o el horario fue reservado por otro usuario'
            )

        except Exception:

            TurnoRepository.rollback()
            raise

    @staticmethod
    def modificar(turno_id, data, usuario):

        try:

            turno = TurnoService.obtener(
                turno_id,
                usuario,
                bloquear=True
            )

            TurnoService.validar_pendiente(turno)

            if usuario.rol == 'administrador':

                estado = data.get('estado')

                if estado not in [
                    'cancelado',
                    'atendido',
                    'ausente'
                ]:
                    raise ValueError('El estado indicado no es valido')

                fecha_hora = datetime.combine(
                    turno.disponibilidad.fecha,
                    turno.disponibilidad.hora
                )

                if estado in ['atendido', 'ausente']:

                    if fecha_hora > DisponibilidadService.ahora():
                        raise ConflictoError(
                            'No se puede registrar la asistencia '
                            'de un turno futuro'
                        )

                turno.estado = estado

            else:

                TurnoService.validar_anticipacion(turno)

                if (
                    'disponibilidad_id' not in data
                    and 'carreras_ids' not in data
                ):
                    raise ValueError('Debe indicar los datos a modificar')

                if 'disponibilidad_id' in data:

                    disponibilidad_id = TurnoService.validar_id(
                        data['disponibilidad_id']
                    )

                    if disponibilidad_id != turno.disponibilidad_id:

                        disponibilidad = (
                            TurnoService.validar_disponibilidad(
                                disponibilidad_id
                            )
                        )

                        turno.disponibilidad = disponibilidad

                if 'carreras_ids' in data:

                    turno.carreras = (
                        TurnoService.validar_carreras(
                            data['carreras_ids']
                        )
                    )

            return TurnoRepository.guardar(turno)

        except IntegrityError:

            TurnoRepository.rollback()

            raise ConflictoError(
                'No se pudo modificar el turno. '
                'El horario puede estar ocupado'
            )

        except Exception:

            TurnoRepository.rollback()
            raise

    @staticmethod
    def eliminar(turno_id, usuario):

        try:

            turno = TurnoService.obtener(
                turno_id,
                usuario,
                bloquear=True
            )

            if turno.estado == 'cancelado':
                TurnoRepository.rollback()
                return

            TurnoService.validar_pendiente(turno)

            if usuario.rol != 'administrador':

                TurnoService.validar_anticipacion(turno)

            turno.estado = 'cancelado'

            TurnoRepository.guardar(turno)

        except Exception:

            TurnoRepository.rollback()
            raise