from flask import Flask , session, render_template, request, redirect, url_for, flash, make_response, jsonify
from io import BytesIO
from flask import send_file
from flask import Blueprint
import jinja2
from jinja2 import Environment, FileSystemLoader
from werkzeug.utils import secure_filename
from pathlib import Path
from werkzeug.security import check_password_hash
import flask
import pymysql
import io
import pdfkit
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, letter
from PIL import Image



from conexion import conectpymy

from pathlib import Path
import os
import tempfile

forms = flask.Blueprint('forms', __name__)