from extensions import db


turno_carrera = db.Table(
    'turno_carrera',

    db.Column(
        'turno_id',
        db.Integer,
        db.ForeignKey('turnos.id'),
        primary_key=True
    ),

    db.Column(
        'carrera_id',
        db.Integer,
        db.ForeignKey('carreras.id'),
        primary_key=True
    )
)