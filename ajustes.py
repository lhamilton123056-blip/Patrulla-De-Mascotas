from flask import Blueprint, render_template, request, redirect, url_for, send_file, session
import pymysql
import io  
ajustes = Blueprint('ajustes', __name__)

@ajustes.route('/principal')
def principal():
    if 'id_usuario' not in session:
        men = "Se necesita iniciar sesión para poder hacer acciones con su cuenta"
        return render_template('Ajustes/ajustes_principal.html', mend=men)
    return render_template('Ajustes/ajustes_principal.html')

@ajustes.route('/cerrar_sesion')
def cerrar_sesion():
    session.clear()
    aser = "Ha cerrado sesión correctamente"
    return render_template("paginas_usuario/inicio.html", cercorr = aser)