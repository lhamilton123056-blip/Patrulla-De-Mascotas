from flask import Flask, render_template, request, redirect, url_for, flash, session, make_response
from flask import  send_from_directory, send_file, Blueprint
import flask
import pymysql
import io
import pdfkit
import jinja2
from pathlib import Path
from conexion import conectpymy
import gevent
import os

from admin import admin_bp 
from forms import forms
from donaciones import donac
from ajustes import ajustes
from chats import chats
from extensiones import socketio 
from veterinarias import veter
from inserts_vet import inserts
from estados_inserts import estados_inserts
from datetime import datetime, timedelta

app = flask.Flask(__name__)
app.config["DEBUG"] = True
app.secret_key = "clave secreta aqui"
app.config['SECRET_KEY'] = 'clave_secreta_segura'
app.config['SESSION_COOKIE_HTTPONLY'] = True  # evita acceso a cookies desde javascript
app.config['SESSION_COOKIE_SECURE'] = True  # requiere https para enviar cookies
#funcino para liminar el cache y que no se pueda volver a la pagina principal mediante la flecha hacia atras

@app.after_request
def no_cache(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, post-check=0, pre-check=0, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "-1"
    return response

# Registro de los blueprints
app.register_blueprint(forms)
app.register_blueprint(admin_bp)
app.register_blueprint(donac)         
app.register_blueprint(ajustes)
app.register_blueprint(chats)
app.register_blueprint(veter)
app.register_blueprint(inserts)
app.register_blueprint(estados_inserts)


socketio.init_app(app) 