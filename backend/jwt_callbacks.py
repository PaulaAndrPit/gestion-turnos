from flask import jsonify
from extensions import jwt, db
from models import Usuario


@jwt.token_verification_loader
def verificar_usuario(jwt_header, jwt_payload):

    usuario_id = jwt_payload.get('sub')

    try:
        usuario = db.session.get(Usuario, int(usuario_id))

    except (ValueError, TypeError):
        return False

    return usuario is not None and usuario.activo


@jwt.token_verification_failed_loader
def usuario_no_valido(jwt_header, jwt_payload):

    return jsonify({
        'mensaje': 'Usuario inexistente o desactivado'
    }), 401