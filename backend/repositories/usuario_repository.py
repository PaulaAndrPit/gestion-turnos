from extensions import db
from models import Usuario


class UsuarioRepository:

    @staticmethod
    def listar():

        return Usuario.query.order_by(
            Usuario.apellido,
            Usuario.nombre
        ).all()

    @staticmethod
    def obtener_por_id(usuario_id, bloquear=False):

        consulta = Usuario.query.filter_by(
            id=usuario_id
        )

        if bloquear:
            consulta = consulta.populate_existing().with_for_update()

        return consulta.first()

    @staticmethod
    def obtener_por_email(email):

        return Usuario.query.filter_by(
            email=email
        ).first()

    @staticmethod
    def obtener_por_dni(dni):

        return Usuario.query.filter_by(
            dni=dni
        ).first()

    @staticmethod
    def guardar(usuario):

        db.session.add(usuario)
        db.session.commit()

        return usuario

    @staticmethod
    def rollback():

        db.session.rollback()