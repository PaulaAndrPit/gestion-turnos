from flask import Blueprint
from flask_jwt_extended import jwt_required

from controllers.usuario_controller import UsuarioController

from utils.decorators import rol_requerido


usuarios_bp = Blueprint(
    'usuarios',
    __name__,
    url_prefix='/api/usuarios'
)


@usuarios_bp.route('', methods=['GET'])
@jwt_required()
@rol_requerido('administrador')
def listar():

    return UsuarioController.listar()


@usuarios_bp.route('/<int:id>', methods=['GET'])
@jwt_required()
@rol_requerido('administrador', 'aspirante')
def obtener(id):

    return UsuarioController.obtener(id)


@usuarios_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
@rol_requerido('administrador', 'aspirante')
def modificar(id):

    return UsuarioController.modificar(id)


@usuarios_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
@rol_requerido('administrador')
def eliminar(id):

    return UsuarioController.eliminar(id)


@usuarios_bp.route('/<int:id>/reactivar', methods=['PUT'])
@jwt_required()
@rol_requerido('administrador')
def reactivar(id):

    return UsuarioController.reactivar(id)


@usuarios_bp.route('/password', methods=['PUT'])
@jwt_required()
@rol_requerido('administrador', 'aspirante')
def cambiar_password():

    return UsuarioController.cambiar_password()