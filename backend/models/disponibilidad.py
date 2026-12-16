from extensions import db


class Disponibilidad(db.Model):

    __tablename__ = 'disponibilidades'

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.Date, nullable=False)
    hora = db.Column(db.Time, nullable=False)
    habilitada = db.Column(db.Boolean, nullable=False, default=True)

    __table_args__ = (
        db.UniqueConstraint('fecha', 'hora', name='uq_fecha_hora'),
    )