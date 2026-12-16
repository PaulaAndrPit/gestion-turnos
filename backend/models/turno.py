from extensions import db
from .turno_carrera import turno_carrera
from sqlalchemy import text

class Turno(db.Model):

    __tablename__ = 'turnos'

    id = db.Column(db.Integer, primary_key=True)

    usuario_id = db.Column(
        db.Integer,
        db.ForeignKey('usuarios.id'),
        nullable=False
    )

    disponibilidad_id = db.Column(
        db.Integer,
        db.ForeignKey('disponibilidades.id'),
        nullable=False
    )

    estado = db.Column(
        db.String(20),
        nullable=False,
        default='pendiente'
    )

    fecha_creacion = db.Column(
        db.DateTime,
        nullable=False,
        server_default=db.func.now()
    )

    usuario = db.relationship(
        'Usuario',
        backref='turnos'
    )

    disponibilidad = db.relationship(
        'Disponibilidad',
        backref='turnos'
    )

    carreras = db.relationship(
        'Carrera',
        secondary=turno_carrera,
        backref='turnos'
    )

    __table_args__ = (
        db.Index(
            'uq_turno_activo_usuario',
            'usuario_id',
            unique=True,
            postgresql_where=text("estado = 'pendiente'")
        ),
        db.Index(
            'uq_turno_activo_disponibilidad',
            'disponibilidad_id',
            unique=True,
            postgresql_where=text("estado = 'pendiente'")
        ),
        db.CheckConstraint(
            "estado IN ('pendiente', 'cancelado', 'atendido', 'ausente')",
            name='ck_turno_estado'
        ),
    )