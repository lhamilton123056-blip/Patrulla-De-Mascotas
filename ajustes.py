from flask import Blueprint, render_template, request, redirect, url_for, send_file, session
import pymysql
import io  
ajustes = Blueprint('ajustes', __name__)