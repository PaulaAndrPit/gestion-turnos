import re

from models import Usuario
from sqlalchemy.exc import IntegrityError
from flask_jwt_extended import create_access_token, create_refresh_token
from repositories.usuario_repository import UsuarioRepository



class AuthService:

    @staticmethod
    def registrar(data):

        campos_obligatorios = [
            'nombre',
            'apellido',
            'dni',
            'numero_preinscripcion',
            'email',
            'telefono',
            'password'
        ]

        for campo in campos_obligatorios:
            if not isinstance(data.get(campo), str) or not data[campo].strip():
                raise ValueError(f'El campo {campo} es obligatorio')

        nombre = data['nombre'].strip()
        apellido = data['apellido'].strip()
        dni = data['dni'].strip()
        numero_preinscripcion = data['numero_preinscripcion'].strip()
        email = data['email'].strip().lower()
        telefono = data['telefono'].strip()
        password = data['password']

        if not dni.isascii() or not dni.isdigit():
            raise ValueError('El DNI solo puede contener numeros')

        if not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', email):
            raise ValueError('El email no es valido')

        if len(password) < 8:
            raise ValueError(
                'La contraseña debe tener al menos 8 caracteres'
            )

        if UsuarioRepository.obtener_por_dni(dni):
            raise ValueError('El DNI ya se encuentra registrado')

        if UsuarioRepository.obtener_por_email(email):
            raise ValueError('El email ya se encuentra registrado')

        usuario = Usuario(
            nombre = nombre,
            apellido = apellido,
            dni = dni,
            numero_preinscripcion = numero_preinscripcion,
            email = email,
            telefono = telefono,
            rol = 'aspirante',
            activo = True
        )

        usuario.set_password(password)

        try:
            UsuarioRepository.guardar(usuario)

        except IntegrityError:
            UsuarioRepository.rollback()

            raise ValueError('El usuario no pudo registrarse. Verifique los datos' )

        return usuario
    
    @staticmethod
    def login(data):

        email = data.get('email')
        password = data.get('password')

        if not isinstance(email, str) or not email.strip():
            raise ValueError('El email es obligatorio')

        if not isinstance(password, str) or not password:
            raise ValueError('La contraseña es obligatoria')

        email = email.strip().lower()

        usuario = UsuarioRepository.obtener_por_email(email)

        if not usuario or not usuario.check_password(password):
            raise PermissionError('Email o contraseña incorrectos')

        if not usuario.activo:
            raise PermissionError('El usuario se encuentra desactivado')

        access_token = create_access_token(
            identity=str(usuario.id),
            additional_claims={'rol': usuario.rol}
        )

        refresh_token = create_refresh_token(
            identity=str(usuario.id)
        )

        return {
            'access_token': access_token,
            'refresh_token': refresh_token,
            'usuario': {
                'id': usuario.id,
                'nombre': usuario.nombre,
                'apellido': usuario.apellido,
                'email': usuario.email,
                'rol': usuario.rol
            }
        }
    
    @staticmethod
    def obtener_usuario(usuario_id):

        usuario = UsuarioRepository.obtener_por_id(int(usuario_id))

        if not usuario or not usuario.activo:
            raise PermissionError('Usuario inexistente o desactivado')

        return usuario
    
    @staticmethod
    def refresh(usuario_id):

        usuario = AuthService.obtener_usuario(usuario_id)

        access_token = create_access_token(
            identity=str(usuario.id),
            additional_claims={'rol': usuario.rol}
        )

        return access_token