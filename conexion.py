import pymysql
import os
from dotenv import load_dotenv

load_dotenv()
db = "patrulla"

def inicializar_bd():
    db = conexion("patrulla", 10, 10)
    db.conn.close()

def conectpymy():
    return pymysql.connect(
        host = "localhost",
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        database = "patrulla"
    )

class conexion:
    conn = None # Guarda la conexion con mysql
    cursor = None # permite ejecutar consultas SQL
    db = None # nombre de la base de datos
    fetch = None # guarda los resultados en una consulta
    n_cols = None # numero esperado de columnas
    n_tab = None # numero esperado de tablas
    
    instrucciones = ["use", "insert", "select", "update", "delete"]
    
    def __init__(self, database, num_columns, num_tablas):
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
            
            
    def conectarDB(self, extension):
        nombre_db = self.db + extension
        query =(
            "SELECT schema_name "
            "FROM information_schema.schemata "
            f"WHERE schema_name = '{nombre_db}'"
        )
        self.execute_query(query)
        existe_db = len(self.getFetch()) > 0

        if not existe_db:
            self.execute_query(
                f"CREATE DATABASE IF NOT EXISTS {nombre_db}"
            )

            self.execute_query(f"USE {nombre_db}")
            self.crear_tablas()

            print("Base de datos creada correctamente")
            return

        self.execute_query(f"USE {nombre_db}")

        query = (
            "SELECT table_name FROM information_schema.tables "
            f"WHERE table_schema = '{nombre_db}'"
        )

        self.execute_query(query)

        tablas_existentes = {
            fila[0] for fila in self.getFetch()
        }

        tablas_esperadas = {
            "cuenta",
            "b_ma_perdida",
            "formmascadop",
            "d_fisicas",
            "d_apadri",
            "d_m_comu",
            "d_m_volun",
            "mensajes_privados",
            "estados_vete",
            "veterinarias"
        }
        if tablas_existentes == tablas_esperadas:
            print("La BD es correcta")

        else:
            print("Las tablas no coinciden")
        
            print("Tablas existentes:", tablas_existentes)
            print("Tablas esperadas:", tablas_esperadas)

            print("Faltantes:", tablas_esperadas - tablas_existentes)
            print("Adicionales:", tablas_existentes - tablas_esperadas)        
    def getFetch(self):
        return self.fetch
        
    def crear_DB(self, extension):
        self.execute_query(f"create schema {self.db+extension}")
        self.execute_query(f"use {self.db+extension}")
        self.crear_tablas()        
        
        
    def execute_query(self, query):
        try:
            print(query)

            self.cursor.execute(query)

            print("___Consulta exitosa")

            # Si la consulta devuelve resultados
            if self.cursor.description is not None:
                self.fetch = self.cursor.fetchall()
                return self.fetch

            # Si no devuelve resultados
            self.conn.commit()
            return 1

        except Exception as e:
            print("_________________> Fallo la consulta")
            print(e)
            return -1
        
        
    def crear_tablas(self):
        instrucciones_creacion = ("CREATE TABLE", "INSERT INTO")
        queries = (
            
            (
            "cuenta(id_usuario int primary key auto_increment, "
                "nombre varchar (40) ,edad int ,tel_us varchar(10), "
                "pais varchar (50),estado varchar(50), email varchar "
                "(40) unique not null, contraseña varchar(255),  "
                "foto MEDIUMBLOB,  fecha_creacion timestamp default current_timestamp);",
            
            "B_ma_perdida( id_perdidas int primary key auto_increment, "
                " nombre_due varchar (60), direccion_due varchar (120), "
                "telefono_due varchar (10), correo_due varchar (40), "
                " nombre_masc varchar (30), tip_masc varchar (20), "
                "raza_masc varchar (30), edad_masc int,alto_masc varchar (25), "
                "longitud_masc varchar (25),color_masc varchar (25), "
                "sexo_masc varchar (15),desc_masc varchar (150),fecha_per date, "
                "estado_per varchar (30),lugar_masc varchar (80), "
                "hora_masc time,cir_masc varchar (150),foto_masc blob, "
                "id_us_env int,collar_per varchar (60), "
                "fecha_creacion_per  timestamp default current_timestamp);",
                
            "FormMascAdop(id_adop int primary key auto_increment, "
                "nombre_ad varchar (60), direccion_ad varchar (120), "
                "estado_ad varchar (30), telefono_ad varchar (10), "
                "correo_ad varchar (40), nombre_mad varchar (30), "
                "tip_ad varchar (20), raza_ad varchar (30), edad_ad int, "
                "alto_ad varchar(25),longitud_ad varchar (25), "
                "color_ad varchar (25),sexo_ad varchar (15), "
                "desc_ad varchar (150),foto_ad blob,id_de_us int, "
                "fecha_creacion timestamp default current_timestamp);",
                
            #Donations
            "D_fisicas(id_dF int primary key auto_increment, "
                "nombre_dF varchar (60), cosas_dF varchar (120), "
                "razon_dF varchar (120),lugar_dF varchar(180), fecha_dF date, "
                "fecha2_dF date,horario_dF varchar(80),correo_dF varchar (120), "
                "estado_dF varchar(30), tel_dF varchar (10));",
                
            "D_apadri(id_dAPA int primary key auto_increment,"
                "nombre_dAPA varchar (60), cosas_dAPA varchar (120), "
                "razon_dAPA varchar (120),datos_dAPA varchar(180), "
                "correo_dAPA varchar (120),estado_dAPA varchar(30), "
                "tel_dAPA varchar(10));",
                
            "D_m_comu(id_dMON int primary key auto_increment, "
                "nombre_dMON varchar (60), razon_dMON varchar (120), "
                "correo_dMON varchar (120),estado_dMON varchar(30), "
                "tel_dMON varchar(10));",
                
            "D_m_volun(id_dMONV int primary key auto_increment, "
                "nombre_dMONV varchar (60), razon_dMONV varchar (120), "
                "correo_dMONV varchar (120),estado_dMONV varchar(30), "
                "tel_dMONV varchar(10));",
                
            #Chats
            "mensajes_privados(remitente varchar(40), "
                "destinatario varchar(40),mensaje TEXT, "
                "timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP);",    
            
            #Countries for veterinarias
            "Estados_vete (id_est int primary key auto_increment, "
                "pais varchar(60),estado varchar(60), "
                "latitud decimal(12, 7),longitud decimal(12, 7), "
                "zoom int);",
            
            "veterinarias(id_veterinaria int primary key auto_increment, "
                "pais varchar(60),estado varchar(60),nombre_vet varchar(100),"
                "referencia varchar (250),"
                
                "lunes varchar(40),martes varchar(40),miercoles varchar(40),"
                "jueves varchar (40),viernes varchar(40),sabado varchar(40),"
                "domingo varchar(40), "
                
                "calle_avenida  varchar(60),numero_calle  int, "
                "telefono varchar(40),colonia   varchar(80), "
                "codigo_postal varchar(20),latitud decimal(12, 7), "
                "longitud decimal(12, 7),imagen1 varchar(200), "
                "imagen2 varchar(200),imagen3 varchar(200));"   
            ),
            
            (
            'cuenta values("1", "Administrador" , null ,null , '
                ' "México", "Aguascalientes" , "AdministradorPDM@gmail.com",'
                ' "adminpdm151020245" , null , null );'    
            )
        )
        
        for c in range(0,2):
            for query in queries[c]:
                self.execute_query(instrucciones_creacion[c] + " " + query)
        self.execute_query("set sql_safe_updates=0")
        # self.inserts()
        
    def detectar_Instruccion(self, query):
        query = query.lower()
        SinEspacios = query.replace(" ","")
        c = 0
        for inst in self.instrucciones:
            if((SinEspacios.split(inst))[0]==""):
                return c
            c+=1
    
    
    # def inserts(self):
        
    # def GetUser():
    # def getRegistro():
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