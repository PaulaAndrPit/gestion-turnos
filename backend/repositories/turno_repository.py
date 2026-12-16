from extensions import db
from models import Turno


class TurnoRepository:

    @staticmethod
    def listar(usuario_id=None):

        consulta = Turno.query

        if usuario_id is not None:
            consulta = consulta.filter_by(
                usuario_id=usuario_id
            )

        return consulta.order_by(
            Turno.fecha_creacion.desc()
        ).all()

    @staticmethod
    def obtener_por_id(turno_id, bloquear=False):

        consulta = Turno.query.filter_by(id=turno_id)

        if bloquear:
            consulta = consulta.with_for_update()

        return consulta.first()

    @staticmethod
    def obtener_pendiente(usuario_id):

        return Turno.query.filter_by(
            usuario_id=usuario_id,
            estado='pendiente'
        ).first()

    @staticmethod
    def guardar(turno):

        db.session.add(turno)
        db.session.commit()

        return turno

    @staticmethod
    def rollback():

        db.session.rollback()