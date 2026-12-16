from flask import Blueprint
from flask_jwt_extended import jwt_required

from controllers.disponibilidad_controller import DisponibilidadController


from utils.decorators import rol_requerido


disponibilidades_bp = Blueprint(
    'disponibilidades',
    __name__,
    url_prefix='/api/disponibilidades'
)


@disponibilidades_bp.route('', methods=['GET'])
@jwt_required()
@rol_requerido('administrador', 'aspirante')
def listar():

    return DisponibilidadController.listar()


@disponibilidades_bp.route('/<int:id>', methods=['GET'])
@jwt_required()
@rol_requerido('administrador', 'aspirante')
def obtener(id):

    return DisponibilidadController.obtener(id)


@disponibilidades_bp.route('', methods=['POST'])
@jwt_required()
@rol_requerido('administrador')
def crear():

    return DisponibilidadController.crear()


@disponibilidades_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
@rol_requerido('administrador')
def modificar(id):

    return DisponibilidadController.modificar(id)


@disponibilidades_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
@rol_requerido('administrador')
def eliminar(id):

    return DisponibilidadController.eliminar(id)


@disponibilidades_bp.route('/generar', methods=['POST'])
@jwt_required()
@rol_requerido('administrador')
def generar():

    return DisponibilidadController.generar()