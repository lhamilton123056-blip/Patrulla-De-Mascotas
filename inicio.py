from flask import Flask, render_template, request, redirect, url_for, flash, session, make_response
from flask import  send_from_directory, send_file, Blueprint
import flask
import pymysql
import io
import pdfkit
import jinja2
from pathlib import Path
from conexion import conectpymy, inicializar_bd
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

inicializar_bd()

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


# Inicio al abrir el proyecto
@app.route('/')
def inicio():
    # id_usuario = session.get('id_usuario')
    # if 'id_usuario' not in session:
    #     return redirect(url_for('login'))
    return render_template("paginas_usuario/inicio.html")


# aqui hiba lo del administrador
# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@      
#                                                       LOGIN PROGRAMADO
@app.route('/login', methods=['GET', 'POST'])
def login():
      if request.method == 'POST':
        email = request.form['email']
        contraseña = request.form['contraseña']
        print("----------------------------------se recibieron los datos------------------------")
        conn = conectpymy()
        cursor = conn.cursor()
        try:
            cursor.execute('select id_usuario, email, contraseña, nombre from cuenta where email = %s and contraseña =  %s', (email, contraseña))

            user = cursor.fetchone()
            if user and user[1] == "AdministradorPDM@gmail.com":
                if user[2] == "adminpdm15102024!!5":  # Aquí debes validar si la contraseña es correcta
                    print("@@@@@@@@@@@@@@@@@ Se capturó el admin correctamente @@@@@@@@@@@@@@@@@")
                    print(f"Email: {user[1]}, Contraseña: {user[2]}")
                return redirect(url_for('admin_bp.menu_admin'))



            if user and user[2] == contraseña:
                print("############################### login exitoso #####################")
                session['id_usuario'] = user[0]
                print(f"ID de usuario almacenado en sesion: {session['id_usuario']}")
                session ['nom_us'] = user[3]
                print(f"Nombre de usuario: {session['nom_us']}")
                return redirect(url_for('inicio'))
            if 'id_usuario' not in session:
                return redirect(url_for('login'))
            else:
                mensaje_err = "Email o contraseña incorrectos"
                print("###################### Email o contraseña incorrectos ##############################")
                return render_template('paginas_usuario/login.html', error = mensaje_err, email = email, contraseña = contraseña)

        except Exception as e:
            print("Error al iniciar sesion", e)
            error_log = "Error al iniciar sesion", e
            return render_template('paginas_usuario/login.html', error = error_log)

        finally:
            cursor.close()
            conn.close()



      return render_template('paginas_usuario/login.html')
  
  
#@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@



#  +++++++++++++++++++++++++++++++++++++++++++++ LAYOUT NAVEGADOR  +++++++++++++++++++++++++++++++++++++++++++++
@app.route('/layout')
def layout():
    id_usuario = session.get('id_usuario')#extrae el id del usuario
    conn = conectpymy()
    cursor = conn.cursor()
    cursor.execute('SELECT foto FROM cuenta WHERE id_usuario = %s', (id_usuario,))
    foto = cursor.fetchone() #busca su foto de perfil por medio del id
    
    conn.close()
    img = 'static/imgs_inicio/imagen_default.png'
    if foto and foto[0]:  # Verifica que haya foto
        return send_file(io.BytesIO(foto[0]), mimetype='image/jpeg')  # Cambia el MIME type si es necesario
    else:
        return send_file(img)
    
    
    
    
    
    
    
    
@app.route('/sus_reportes')
def sus_reportes():
    return render_template("paginas_usuario/sus_reportes.html")

@app.route('/editar_perfil')
def editar_perfil():
    id_usuario = session.get('id_usuario')
    if not id_usuario:
        return redirect(url_for('login'))  # O la página que desees para redirigir al usuario


    conn = conectpymy()
    cursor = conn.cursor()
    cursor.execute('''SELECT id_usuario, nombre FROM cuenta WHERE id_usuario = %s''', (id_usuario,))
    dato  = cursor.fetchone()
    conn.close()
    if dato is None:
        return "Usuario no encontrado", 404 
    return render_template('paginas_usuario/editar_perfil.html', com=dato)
# http://127.0.0.1:5500  para ir rápido y solo copiar y pegar xdxd
if __name__ == "__main__":
    socketio.run(app, host='127.0.0.1', port=5500, debug=True)
    #app.run(host='127.0.0.1', port=5500, debug=True)


#     @"%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -InputFormat None -ExecutionPolicy Bypass -Command "iex ((New-Object System.Net.WebClient).DownloadString('https://chocolatey.org/install.ps1'))" && SET "PATH=%PATH%;%ALLUSERSPROFILE%\chocolatey\bin"
#     choco install wkhtmltopdf
#     pip install pdfkit