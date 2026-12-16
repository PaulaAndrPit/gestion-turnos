from extensions import db


class Carrera(db.Model):

    __tablename__ = 'carreras'

    id = db.Column(db.Integer, primary_key=True)

    nombre = db.Column(
        db.String(150),
        unique=True,
        nullable=False
    )

    activa = db.Column(
        db.Boolean,
        nullable=False,
        default=True
    )