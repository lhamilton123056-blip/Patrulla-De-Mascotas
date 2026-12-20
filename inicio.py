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