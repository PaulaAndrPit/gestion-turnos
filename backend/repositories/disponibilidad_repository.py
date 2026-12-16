from extensions import db
from models import Disponibilidad, Turno


class DisponibilidadRepository:

    @staticmethod
    def listar(solo_libres=False, ahora=None):

        consulta = Disponibilidad.query

        if solo_libres:

            consulta = consulta.filter(
                Disponibilidad.habilitada.is_(True),

                ~Disponibilidad.turnos.any(
                    Turno.estado == 'pendiente'
                ),

                db.or_(
                    Disponibilidad.fecha > ahora.date(),

                    db.and_(
                        Disponibilidad.fecha == ahora.date(),
                        Disponibilidad.hora > ahora.time()
                    )
                )
            )

        return consulta.order_by(
            Disponibilidad.fecha,
            Disponibilidad.hora
        ).all()

    @staticmethod
    def obtener_por_id(disponibilidad_id, bloquear=False):

        consulta = Disponibilidad.query.filter_by(
            id=disponibilidad_id
        )

        if bloquear:
            consulta = consulta.with_for_update()

        return consulta.first()

    @staticmethod
    def obtener_por_fecha_hora(fecha, hora):

        return Disponibilidad.query.filter_by(
            fecha=fecha,
            hora=hora
        ).first()

    @staticmethod
    def tiene_turnos(disponibilidad_id):

        return Turno.query.filter_by(
            disponibilidad_id=disponibilidad_id
        ).first() is not None

    @staticmethod
    def esta_ocupada(disponibilidad_id):

        return Turno.query.filter_by(
            disponibilidad_id=disponibilidad_id,
            estado='pendiente'
        ).first() is not None

    @staticmethod
    def guardar(disponibilidad):

        db.session.add(disponibilidad)
        db.session.commit()

        return disponibilidad

    @staticmethod
    def guardar_varias(disponibilidades):

        db.session.add_all(disponibilidades)
        db.session.commit()

        return disponibilidades

    @staticmethod
    def rollback():

        db.session.rollback()