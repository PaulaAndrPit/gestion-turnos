from datetime import datetime, date, time, timedelta
from zoneinfo import ZoneInfo

from sqlalchemy.exc import IntegrityError

from models import Disponibilidad

from repositories.disponibilidad_repository import DisponibilidadRepository

from utils.exceptions import RecursoNoEncontradoError, ConflictoError


class DisponibilidadService:

    @staticmethod
    def ahora():

        return datetime.now(
            ZoneInfo('America/Argentina/Buenos_Aires')
        ).replace(tzinfo=None)

    @staticmethod
    def convertir_fecha(valor):

        if not isinstance(valor, str):
            raise ValueError('La fecha es obligatoria')

        try:
            fecha = date.fromisoformat(valor)

        except ValueError:
            raise ValueError(
                'La fecha debe tener formato AAAA-MM-DD'
            )

        if fecha.isoformat() != valor:
            raise ValueError(
                'La fecha debe tener formato AAAA-MM-DD'
            )

        return fecha

    @staticmethod
    def convertir_hora(valor):

        if not isinstance(valor, str):
            raise ValueError('La hora es obligatoria')

        try:
            hora = datetime.strptime(
                valor,
                '%H:%M'
            ).time()

        except ValueError:
            raise ValueError(
                'La hora debe tener formato HH:MM'
            )

        return hora

    @staticmethod
    def validar_fecha(fecha):

        if fecha < DisponibilidadService.ahora().date():
            raise ValueError(
                'No se permiten fechas anteriores a la actual'
            )

        if fecha.weekday() >= 5:
            raise ValueError(
                'Solo se permite atencion de lunes a viernes'
            )

    @staticmethod
    def validar_horario(fecha, hora):

        DisponibilidadService.validar_fecha(fecha)

        turno_manana = time(9, 0) <= hora < time(12, 0)

        turno_tarde = time(15, 0) <= hora < time(18, 0)

        if not (turno_manana or turno_tarde):
            raise ValueError(
                'El horario debe estar entre las 09:00 y 12:00 '
                'o entre las 15:00 y 18:00'
            )

        if hora.minute % 5 != 0:
            raise ValueError(
                'Los horarios deben tener intervalos de 5 minutos'
            )

        fecha_hora = datetime.combine(fecha, hora)

        if fecha_hora <= DisponibilidadService.ahora():
            raise ValueError(
                'No se permiten horarios que ya transcurrieron'
            )

    @staticmethod
    def listar(rol):

        solo_libres = rol != 'administrador'

        return DisponibilidadRepository.listar(
            solo_libres,
            DisponibilidadService.ahora()
        )

    @staticmethod
    def obtener(disponibilidad_id, rol, bloquear=False):

        disponibilidad = (
            DisponibilidadRepository.obtener_por_id(
                disponibilidad_id,
                bloquear=bloquear
            )
        )

        if not disponibilidad:
            raise RecursoNoEncontradoError(
                'La disponibilidad no existe'
            )

        if rol != 'administrador':

            fecha_hora = datetime.combine(
                disponibilidad.fecha,
                disponibilidad.hora
            )

            if (
                not disponibilidad.habilitada
                or fecha_hora <= DisponibilidadService.ahora()
                or DisponibilidadRepository.esta_ocupada(
                    disponibilidad.id
                )
            ):
                raise RecursoNoEncontradoError(
                    'El horario no se encuentra disponible'
                )

        return disponibilidad

    @staticmethod
    def crear(data):

        fecha = DisponibilidadService.convertir_fecha(
            data.get('fecha')
        )

        hora = DisponibilidadService.convertir_hora(
            data.get('hora')
        )

        DisponibilidadService.validar_horario(fecha, hora)

        existente = (
            DisponibilidadRepository.obtener_por_fecha_hora(
                fecha,
                hora
            )
        )

        if existente:
            raise ConflictoError('El horario ya existe')

        disponibilidad = Disponibilidad(
            fecha=fecha,
            hora=hora,
            habilitada=True
        )

        try:
            return DisponibilidadRepository.guardar(
                disponibilidad
            )

        except IntegrityError:
            DisponibilidadRepository.rollback()
            raise ConflictoError(
                'No se pudo crear la disponibilidad'
            )

    @staticmethod
    def modificar(disponibilidad_id, data):

        disponibilidad = DisponibilidadService.obtener(
            disponibilidad_id,
            'administrador',
            bloquear=True
        )
        

        fecha = DisponibilidadService.convertir_fecha(
            data.get(
                'fecha',
                disponibilidad.fecha.isoformat()
            )
        )

        hora = DisponibilidadService.convertir_hora(
            data.get(
                'hora',
                disponibilidad.hora.strftime('%H:%M')
            )
        )

        habilitada = data.get(
            'habilitada',
            disponibilidad.habilitada
        )

        if not isinstance(habilitada, bool):
            raise ValueError(
                'El campo habilitada debe ser booleano'
            )

        cambia_horario = (
            fecha != disponibilidad.fecha
            or hora != disponibilidad.hora
        )

        if cambia_horario:

            if DisponibilidadRepository.tiene_turnos(
                disponibilidad.id
            ):
                raise ConflictoError(
                    'No se puede modificar un horario '
                    'que tiene turnos asociados'
                )

            DisponibilidadService.validar_horario(fecha, hora)

        if habilitada and not disponibilidad.habilitada:

            DisponibilidadService.validar_horario(fecha, hora)

        if not habilitada:

            if DisponibilidadRepository.esta_ocupada(
                disponibilidad.id
            ):
                raise ConflictoError(
                    'No se puede deshabilitar un horario ocupado'
                )

        existente = (
            DisponibilidadRepository.obtener_por_fecha_hora(
                fecha,
                hora
            )
        )

        if existente and existente.id != disponibilidad.id:
            raise ConflictoError('El horario ya existe')

        disponibilidad.fecha = fecha
        disponibilidad.hora = hora
        disponibilidad.habilitada = habilitada

        try:
            return DisponibilidadRepository.guardar(
                disponibilidad
            )

        except IntegrityError:
            DisponibilidadRepository.rollback()
            raise ConflictoError(
                'No se pudo modificar la disponibilidad'
            )

    @staticmethod
    def eliminar(disponibilidad_id):

        disponibilidad = DisponibilidadService.obtener(
            disponibilidad_id,
            'administrador',
            bloquear=True
        )

        if DisponibilidadRepository.esta_ocupada(
            disponibilidad.id
        ):
            raise ConflictoError(
                'No se puede eliminar un horario ocupado'
            )

        disponibilidad.habilitada = False

        DisponibilidadRepository.guardar(disponibilidad)

    @staticmethod
    def generar(data):

        fecha = DisponibilidadService.convertir_fecha(
            data.get('fecha')
        )

        DisponibilidadService.validar_fecha(fecha)

        disponibilidades = []

        franjas = [
            (time(9, 0), time(12, 0)),
            (time(15, 0), time(18, 0))
        ]

        ahora = DisponibilidadService.ahora()

        for inicio, fin in franjas:

            actual = datetime.combine(fecha, inicio)

            limite = datetime.combine(fecha, fin)

            while actual < limite:

                hora = actual.time()

                existente = (
                    DisponibilidadRepository.obtener_por_fecha_hora(
                        fecha,
                        hora
                    )
                )

                if actual > ahora and not existente:

                    disponibilidad = Disponibilidad(
                        fecha=fecha,
                        hora=hora,
                        habilitada=True
                    )

                    disponibilidades.append(disponibilidad)

                actual += timedelta(minutes=5)

        if not disponibilidades:
            return []

        try:
            return DisponibilidadRepository.guardar_varias(
                disponibilidades
            )

        except IntegrityError:
            DisponibilidadRepository.rollback()
            raise ConflictoError(
                'No se pudieron generar las disponibilidades'
            )
    @staticmethod
    def esta_ocupada(disponibilidad_id):

        return DisponibilidadRepository.esta_ocupada(
            disponibilidad_id
        )