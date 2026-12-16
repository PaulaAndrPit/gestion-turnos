from extensions import db
from models import Carrera


class CarreraRepository:

    @staticmethod
    def listar(solo_activas=False):

        consulta = Carrera.query

        if solo_activas:
            consulta = consulta.filter_by(activa=True)

        return consulta.order_by(Carrera.nombre).all()

    @staticmethod
    def obtener_por_id(carrera_id):

        return db.session.get(Carrera, carrera_id)

    @staticmethod
    def obtener_por_nombre(nombre):

        return Carrera.query.filter_by(nombre=nombre).first()

    @staticmethod
    def guardar(carrera):

        db.session.add(carrera)
        db.session.commit()

        return carrera

    @staticmethod
    def rollback():

        db.session.rollback()