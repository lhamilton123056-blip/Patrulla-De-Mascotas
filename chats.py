from flask import Flask, Blueprint, render_template, request, redirect, url_for, flash, session, send_file
from flask_socketio import emit
from extensiones import socketio  # Importa socketio desde extensiones
from conexion import conectpymy
import io
import flask

chats = Blueprint('chats', __name__)