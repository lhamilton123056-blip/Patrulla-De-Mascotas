from flask import Blueprint, render_template, request, redirect, url_for, send_file
import pymysql
import io  
from conexion import conectpymy
donac = Blueprint('donaciones', __name__)