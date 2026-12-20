from flask import Flask, render_template, request, redirect, url_for, flash, session, make_response
from flask import send_file, Blueprint
from flask import Flask, render_template, request, redirect, url_for, flash, session, make_response, send_file, Blueprint
from werkzeug.security import check_password_hash
import flask
import pymysql
from conexion import conectpymy
estados_inserts = flask.Blueprint('estados_inserts', __name__)

def insertar_estadosvet():
    estados_data = []