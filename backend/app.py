from flask import Flask, jsonify

from config import Config
from extensions import db, migrate, jwt, cors

from models import Usuario, Carrera, Disponibilidad, Turno
from routes.auth_routes import auth_bp
from routes.carrera_routes import carreras_bp
from routes.disponibilidad_routes import disponibilidades_bp
from routes.turno_routes import turnos_bp
from routes.usuario_routes import usuarios_bp

import jwt_callbacks


app = Flask(__name__)


app.config.from_object(Config)

db.init_app(app)
migrate.init_app(app, db)
jwt.init_app(app)
cors.init_app(app)


app.register_blueprint(auth_bp)
app.register_blueprint(carreras_bp)
app.register_blueprint(disponibilidades_bp)
app.register_blueprint(turnos_bp)
app.register_blueprint(usuarios_bp)

@app.route("/")
def inicio():
    return jsonify({
        "mensaje": "API de gestion de turnos funcionando correctamente"
    })


