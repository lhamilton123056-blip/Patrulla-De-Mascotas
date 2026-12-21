from flask import Blueprint, render_template, request, redirect, url_for, send_file
import pymysql
import io  
from conexion import conectpymy
donac = Blueprint('donaciones', __name__)

@donac.route('/D_Fisicas', methods=['GET', 'POST'])
def D_Fisicas(): 
    return render_template('Donaciones/D_Fisicas.html')


# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ DONACIONES DE APADRINAMIENTOS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@donac.route('/D_d_Apadrinamientos', methods=['GET', 'POST'])
def D_d_Apadrinamientos(): 
    return render_template('Donaciones/D_d_Apadrinamientos.html')


# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ DONACIONES MONETARIAS PARA VOLUNTARIOS @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@donac.route('/D_m_volun', methods=['GET', 'POST'])
def D_m_volun():
    return render_template('Donaciones/D_m_volun.html')


# @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@ DONACIONES MONETARIAS PARA LA COMUNIDAD @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@donac.route('/D_m_comu', methods = ['GET', 'POST'])

def D_m_comu():
    return render_template('Donaciones/D_m_comu.html')