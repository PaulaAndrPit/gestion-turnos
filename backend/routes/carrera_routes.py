from flask import Blueprint
from flask_jwt_extended import jwt_required

from controllers.carrera_controller import CarreraController
from utils.decorators import rol_requerido


carreras_bp = Blueprint(
    'carreras',
    __name__,
    url_prefix='/api/carreras'
)


@carreras_bp.route('', methods=['GET'])
@jwt_required()
@rol_requerido('administrador', 'aspirante')
def listar():

    return CarreraController.listar()


@carreras_bp.route('/<int:id>', methods=['GET'])
@jwt_required()
@rol_requerido('administrador', 'aspirante')
def obtener(id):

    return CarreraController.obtener(id)


@carreras_bp.route('', methods=['POST'])
@jwt_required()
@rol_requerido('administrador')
def crear():

    return CarreraController.crear()


@carreras_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
@rol_requerido('administrador')
def modificar(id):

    return CarreraController.modificar(id)


@carreras_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
@rol_requerido('administrador')
def eliminar(id):

    return CarreraController.eliminar(id)