import re 

from sqlalchemy.exc import IntegrityError

from repositories.usuario_repository import UsuarioRepository
from repositories.turno_repository import TurnoRepository

from utils.exceptions import RecursoNoEncontradoError, ConflictoError


class UsuarioService:

    @staticmethod
    def listar():

        return UsuarioRepository.listar()

    @staticmethod
    def obtener(usuario_id, usuario_actual, bloquear=False):

        if (
            usuario_actual.rol != 'administrador'
            and usuario_actual.id != usuario_id
        ):
            raise RecursoNoEncontradoError(
                'El usuario no existe'
            )

        usuario = UsuarioRepository.obtener_por_id(
            usuario_id,
            bloquear=bloquear
        )

        if not usuario:
            raise RecursoNoEncontradoError(
                'El usuario no existe'
            )

        return usuario

    @staticmethod
    def validar_texto(valor, campo, longitud_maxima):

        if not isinstance(valor, str) or not valor.strip():

            raise ValueError(
                f'El campo {campo} es obligatorio'
            )

        valor = valor.strip()

        if len(valor) > longitud_maxima:

            raise ValueError(
                f'El campo {campo} no puede superar '
                f'los {longitud_maxima} caracteres'
            )

        return valor

    @staticmethod
    def modificar(usuario_id, data, usuario_actual):

        try:

            usuario = UsuarioService.obtener(
                usuario_id,
                usuario_actual,
                bloquear=True
            )

            if (
                usuario.rol == 'administrador'
                and usuario.id != usuario_actual.id
            ):
                raise PermissionError(
                    'No puede modificar otro administrador'
                )

            campos_permitidos = {
                'nombre',
                'apellido',
                'dni',
                'numero_preinscripcion',
                'email',
                'telefono'
            }

            if not data:
                raise ValueError(
                    'Debe indicar los datos a modificar'
                )

            if set(data) - campos_permitidos:
                raise ValueError(
                    'Se enviaron campos que no se pueden modificar'
                )

            if 'nombre' in data:

                usuario.nombre = UsuarioService.validar_texto(
                    data['nombre'],
                    'nombre',
                    100
                )

            if 'apellido' in data:

                usuario.apellido = UsuarioService.validar_texto(
                    data['apellido'],
                    'apellido',
                    100
                )

            if 'dni' in data:

                dni = UsuarioService.validar_texto(
                    data['dni'],
                    'dni',
                    15
                )

                if not dni.isascii() or not dni.isdigit():

                    raise ValueError(
                        'El DNI solo puede contener numeros'
                    )

                existente = UsuarioRepository.obtener_por_dni(
                    dni
                )

                if existente and existente.id != usuario.id:

                    raise ConflictoError(
                        'El DNI ya se encuentra registrado'
                    )

                usuario.dni = dni

            if 'email' in data:

                email = UsuarioService.validar_texto(
                    data['email'],
                    'email',
                    120
                ).lower()

                if not re.fullmatch(
                    r'[^@\s]+@[^@\s]+\.[^@\s]+',
                    email
                ):
                    raise ValueError(
                        'El email no es valido'
                    )

                existente = UsuarioRepository.obtener_por_email(
                    email
                )

                if existente and existente.id != usuario.id:

                    raise ConflictoError(
                        'El email ya se encuentra registrado'
                    )

                usuario.email = email

            if 'telefono' in data:

                usuario.telefono = UsuarioService.validar_texto(
                    data['telefono'],
                    'telefono',
                    30
                )

            if 'numero_preinscripcion' in data:

                if usuario.rol != 'aspirante':

                    raise ValueError(
                        'Solo los aspirantes tienen preinscripcion'
                    )

                usuario.numero_preinscripcion = (
                    UsuarioService.validar_texto(
                        data['numero_preinscripcion'],
                        'numero_preinscripcion',
                        30
                    )
                )

            return UsuarioRepository.guardar(usuario)

        except IntegrityError:

            UsuarioRepository.rollback()

            raise ConflictoError(
                'El DNI o el email ya se encuentra registrado'
            )

        except Exception:

            UsuarioRepository.rollback()
            raise

    @staticmethod
    def eliminar(usuario_id, usuario_actual):

        try:

            usuario = UsuarioService.obtener(
                usuario_id,
                usuario_actual,
                bloquear=True
            )

            if usuario.rol == 'administrador':

                raise PermissionError(
                    'No se puede desactivar un administrador'
                )

            if TurnoRepository.obtener_pendiente(usuario.id):

                raise ConflictoError(
                    'Debe cancelar el turno pendiente '
                    'antes de desactivar al usuario'
                )

            usuario.activo = False

            UsuarioRepository.guardar(usuario)

        except Exception:

            UsuarioRepository.rollback()
            raise

    @staticmethod
    def reactivar(usuario_id, usuario_actual):

        try:

            usuario = UsuarioService.obtener(
                usuario_id,
                usuario_actual,
                bloquear=True
            )

            if usuario.rol != 'aspirante':

                raise PermissionError(
                    'Solo se pueden reactivar aspirantes'
                )

            usuario.activo = True

            return UsuarioRepository.guardar(usuario)

        except Exception:

            UsuarioRepository.rollback()
            raise

    @staticmethod
    def cambiar_password(data, usuario_actual):

        try:

            password_actual = data.get('password_actual')

            password_nueva = data.get('password_nueva')

            if not isinstance(password_actual, str) or not password_actual:

                raise ValueError(
                    'Debe ingresar la contraseña actual'
                )

            if not isinstance(password_nueva, str):

                raise ValueError(
                    'Debe ingresar la nueva contraseña'
                )

            if len(password_nueva) < 8:

                raise ValueError(
                    'La nueva contraseña debe tener '
                    'al menos 8 caracteres'
                )

            usuario = UsuarioRepository.obtener_por_id(
                usuario_actual.id,
                bloquear=True
            )

            if not usuario or not usuario.activo:

                raise PermissionError(
                    'El usuario no se encuentra activo'
                )

            if not usuario.check_password(password_actual):

                raise PermissionError(
                    'La contraseña actual es incorrecta'
                )

            if usuario.check_password(password_nueva):

                raise ValueError(
                    'La nueva contraseña debe ser diferente '
                    'de la contraseña actual'
                )

            usuario.set_password(password_nueva)

            UsuarioRepository.guardar(usuario)

        except Exception:

            UsuarioRepository.rollback()
            raise