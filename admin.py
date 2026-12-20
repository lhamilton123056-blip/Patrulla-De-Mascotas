from flask import Blueprint, render_template, request, redirect, url_for, send_file
import pymysql
import io
import flask
from conexion import conectpymy

# Crear un Blueprint para las rutas de administración
admin_bp = Blueprint('admin_bp', __name__)
