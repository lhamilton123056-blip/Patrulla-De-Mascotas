import flask
from conexion import conectpymy
inserts = flask.Blueprint('inserts', __name__)

def insertar_veterinarias():
    veterinarias_data = []
