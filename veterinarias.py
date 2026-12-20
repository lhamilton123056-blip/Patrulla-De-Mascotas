from flask import Flask , session, render_template, request, redirect, url_for, flash
from flask import send_file
from flask import Blueprint
import flask
import pymysql
import io
import pdfkit
import jinja2
import jsonify
from pathlib import Path
import os
from conexion import conectpymy
from inserts_vet import insertar_veterinarias 
from estados_inserts import insertar_estadosvet
veter = flask.Blueprint('veter', __name__)