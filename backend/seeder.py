from getpass import getpass

from app import app
from extensions import db
from models import Usuario


def crear_administrador():

    with app.app_context():

        email = 'admin@example.com'
        dni = '99999999'

        administrador = Usuario.query.filter_by(
            email=email
        ).first()

        if administrador:

            if administrador.rol == 'administrador':
                print('El administrador ya existe')
            else:
                print('El email pertenece a otro usuario')

            return

        if Usuario.query.filter_by(dni=dni).first():
            print('El DNI ya se encuentra registrado')
            return

        password = getpass('Ingrese la contraseña del administrador: ')

        if len(password) < 8 or not password.strip():
            print('La contraseña debe tener al menos 8 caracteres')
            return

        administrador = Usuario(
            nombre='Administrador',
            apellido='Sistema',
            dni=dni,
            email=email,
            rol='administrador',
            activo=True
        )

        administrador.set_password(password)

        db.session.add(administrador)
        db.session.commit()

        print('Administrador creado correctamente')


if __name__ == '__main__':
    crear_administrador()