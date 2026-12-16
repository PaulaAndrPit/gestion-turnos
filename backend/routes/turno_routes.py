from flask import Blueprint
from flask_jwt_extended import jwt_required

from controllers.turno_controller import TurnoController

from utils.decorators import rol_requerido


turnos_bp = Blueprint(
    'turnos',
    __name__,
    url_prefix='/api/turnos'
)


@turnos_bp.route('', methods=['GET'])
@jwt_required()
@rol_requerido('administrador', 'aspirante')
def listar():

    return TurnoController.listar()


@turnos_bp.route('/<int:id>', methods=['GET'])
@jwt_required()
@rol_requerido('administrador', 'aspirante')
def obtener(id):

    return TurnoController.obtener(id)


@turnos_bp.route('', methods=['POST'])
@jwt_required()
@rol_requerido('aspirante')
def crear():

    return TurnoController.crear()


@turnos_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
@rol_requerido('administrador', 'aspirante')
def modificar(id):

    return TurnoController.modificar(id)


@turnos_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
@rol_requerido('administrador', 'aspirante')
def eliminar(id):

    return TurnoController.eliminar(id)