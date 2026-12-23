import pymysql
import os
from dotenv import load_dotenv
db = "patrulla"

class conexion:
    conn = None # Guarda la conexion con mysql
    cursor = None # permite ejecutar consultas SQL
    db = None # nombre de la base de datos
    fetch = None # guarda los resultados en una consulta
    n_cols = None # numero esperado de columnas
    n_tab = None # numero esperado de tablas
    
    instrucciones = ["use", "insert", "select", "update", "delete"]
    
    def _init_(self, database, num_columns, num_tablas):
        self.ConexionSQL()
        self.n_tab = num_tablas
        self.db = database
        self.n_cols = num_columns
        self.cursor = self.conn.cursor()
        self.conectarDB("")
    def ConexionSQL(self):
        try:
            # print("conexion 1")
            self.conn = pymysql.connect(host = 'localhost', 
                        user = os.getenv("DB_USER"), password=os.getenv("DB_PASSWORD"))
        except:
            # print("conexion 2")
            self.conn = pymysql.connect(host = 'localhost', user = 'root', password="")
    def conectarDB():
        
        
    # def execute_query(self, query):
    # def detectar_Instruccion():
    # def inserts():
    # def crear_tablas(self):
    # def GetUser():
    # def getRegistro():
    # def crear_DB():
    # def getFetch():
    # def reiniciarContatorAuto(self):
    # def close(self):
    


# def conectpymy():
#     mypys = pymysql.connect(
#         host = 'localhost',
#         user = 'root',
#         passwd = '',
#         db = 'patrulla'
#     )
#     return mypys