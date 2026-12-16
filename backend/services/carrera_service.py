from models import Carrera
from repositories.carrera_repository import CarreraRepository
from utils.exceptions import RecursoNoEncontradoError, ConflictoError
from sqlalchemy.exc import IntegrityError


class CarreraService:

    @staticmethod
    def validar_nombre(nombre):

        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError('El nombre es obligatorio')

        nombre = nombre.strip()

        if len(nombre) > 150:
            raise ValueError(
                'El nombre no puede superar los 150 caracteres'
            )

        return nombre

    @staticmethod
    def listar(rol):

        solo_activas = rol != 'administrador'

        return CarreraRepository.listar(solo_activas)

    @staticmethod
    def obtener(carrera_id, rol):

        carrera = CarreraRepository.obtener_por_id(carrera_id)

        if not carrera:
            raise RecursoNoEncontradoError('La carrera no existe')

        if rol != 'administrador' and not carrera.activa:
            raise RecursoNoEncontradoError('La carrera no existe')

        return carrera

    @staticmethod
    def crear(data):

        nombre = CarreraService.validar_nombre(data.get('nombre'))

        if CarreraRepository.obtener_por_nombre(nombre):
            raise ConflictoError('La carrera ya existe')

        carrera = Carrera(
            nombre=nombre,
            activa=True
        )

        try:
            return CarreraRepository.guardar(carrera)

        except IntegrityError:
            CarreraRepository.rollback()
            raise ConflictoError('No se pudo crear la carrera')

    @staticmethod
    def modificar(carrera_id, data):

        carrera = CarreraService.obtener(
            carrera_id,
            'administrador'
        )

        nombre = CarreraService.validar_nombre(data.get('nombre'))

        existente = CarreraRepository.obtener_por_nombre(nombre)

        if existente and existente.id != carrera.id:
            raise ConflictoError('La carrera ya existe')

        activa = data.get('activa', carrera.activa)

        if not isinstance(activa, bool):
            raise ValueError('El campo activa debe ser booleano')

        carrera.nombre = nombre
        carrera.activa = activa

        try:
            return CarreraRepository.guardar(carrera)

        except IntegrityError:
            CarreraRepository.rollback()
            raise ConflictoError('No se pudo modificar la carrera')

    @staticmethod
    def eliminar(carrera_id):

        carrera = CarreraService.obtener(
            carrera_id,
            'administrador'
        )

        carrera.activa = False

        CarreraRepository.guardar(carrera)